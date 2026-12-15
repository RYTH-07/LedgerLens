# LedgerLens: Product

## Overview
LedgerLens is an anti-money-laundering risk scorer. The user uploads a CSV of bank transactions and receives a ranked list of transactions by laundering risk, with reasons, a downloadable PDF report (including a plain-language case summary) and a scored CSV.

## Who it is for
A compliance analyst reviewing a batch of transactions. For demos: a professor or evaluator uploading the sample file.

## How it works
- Accounts are vertices and transactions are weighted, directed edges.
- Graph features (degree, repeated pairs, flow through accounts, short cycles) are combined with transaction features.
- Models score every transaction: supervised (tree-based) and unsupervised (Isolation Forest, One-Class SVM, which need no labels). A GNN is a stretch goal.
- Features for each transaction use only data from before that transaction.

## Research question
Can we flag individual suspicious transactions (not just accounts) on time-split data? How much do graph features add over plain features? How do unsupervised methods compare with supervised ones, measured as precision at fixed recall and recall within a fixed alert budget?

## Pages
Upload, Validation, Results, Transaction detail, Account view, Report and export, Methodology.

## Output
Ranked table with reasons, account view, PDF report with a case summary, scored CSV.

## Non-goals and wording
- CSV only in v1. No quantum methods (dropped 14 Dec 2026, see DECISIONS.md).
- Wording: "laundering-like patterns", "risk indicator", "case summary". Never "fraud confirmed", "scam detected" or "SAR" (a legal filing we do not produce).
- The case summary is built from fixed sentence templates filled with computed facts. No LLM at runtime.
- Uploads are temporary, auto-deleted, and never logged.
