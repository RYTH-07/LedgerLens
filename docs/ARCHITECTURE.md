# Architecture

## Flow
```
IBM AML raw CSV
  -> loader (renames columns, time-based split 60/20/20)            [Deepshika]
  -> transactions + graph (accounts = nodes, transfers = edges)
  -> features, past data only: behavioural (A) + graph (B)          [Deepshika]
  -> supervised models (LogReg / RF / XGBoost)                      [Deepshika]
  -> unsupervised models (Isolation Forest / One-Class SVM)         [Savitha]
  -> GNN edge classifier (stretch)                                  [Savitha]
  -> evaluation harness -> results/evaluation.json                  [Savitha]
  -> saved models + importable feature module  ----------------+
                                                               v
Web app [Rythan]: upload -> validate -> score -> ranked table -> reasons -> account view -> PDF report / CSV
                  Methodology page reads results/evaluation.json
```

## Interfaces between members
| Interface | Producer | Consumer | Notes |
|---|---|---|---|
| Input schema (docs/SCHEMA.md) | Deepshika | Rythan | Clean column names; raw-to-clean mapping lives in the loader |
| Sample CSV (1,000 rows) + expected scores | Deepshika | Rythan | Used for the parity test |
| Feature module (importable, unit-tested) | Deepshika | Rythan | Imported by the API, never copied |
| Saved model + version tag | Deepshika, Savitha | Rythan | Loaded once at startup |
| Features glossary: name, meaning, plain-English phrase | Deepshika | Rythan | Feeds the reasons panel and the case summary |
| SHAP-based explanation for one row | Deepshika | Rythan | |
| Unsupervised module + saved model | Savitha | Rythan | Fit mode decision in DECISIONS.md |
| results/evaluation.json | Savitha | Rythan | Fields below |

## evaluation.json: suggested fields (confirm with Savitha)
test_fraud_rate; split dates; seeds; per model: name, tier, feature_set, ap_mean, ap_std, precision_at_recall {1, 5, 10}, recall_at_alert_budget {0.1%, 1%}, per_typology_recall, train_seconds, score_seconds; ablation rows (with vs without graph features); best model on all data as the ceiling.

## Leakage rule (applies to everything)
Every account total, degree and count is "as of that transaction's time", computed from earlier rows only, never from the whole file. A test recomputes sample rows from earlier data only and compares with stored values.

## Serving rules
- Scores are computed when a file is uploaded; models are loaded once at startup.
- Uploads are held temporarily, deleted after a set time, and file contents are never logged.
- One Docker container: the built website is served by the API.
