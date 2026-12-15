# Decisions

Format: date, decision, reason.

- 2026-12-08: Flag suspicious transactions (main) and accounts (secondary). Main dataset: IBM AML. Reason: almost nobody has studied transaction-level detection, and IBM AML labels transactions.
- 2026-12-08: Time-based splits (60/20/20); claims limited to what we measured. Reason: random splits leak the future into training.
- 2026-12-08: Three model tiers: plain features, plus graph features, GNN (stretch); plus an unsupervised track. Reason: fair comparison; the literature says graph features help only a little.
- 2026-12-08: Roles: Deepshika data + supervised models; Rythan backend + dashboard + deploy. (Savitha's role redefined on 2026-12-14.)
- 2026-12-11: Product is CSV upload, ranked scores, PDF report.
- 2026-12-11: CSV only in v1. Reason: scope.
- 2026-12-14: Quantum part dropped. Reason: the papers we read show small or no advantage under controlled comparisons, and the team prefers depth in ML and the product.
- 2026-12-14: Savitha owns unsupervised models, the evaluation harness and the GNN stretch tier.

## Open (decide and log)
- Stack. Proposal: FastAPI + React/Vite, one Docker container, PDF built server-side. Fallback: Streamlit if the React shell is not working by the end of Week 2.
- Hosting.
- Starting row cap (proposal: 50,000 rows; final number from measured memory).
- Pinned Python and Node versions.
- Unsupervised mode on upload: pre-trained on the IBM training period without labels (default), or fitted on the uploaded file.
- Where saved models live (committed in models/ if small; otherwise a GitHub release).

## Parking lot (not in v1)
- Quantum kernels
- Temporal replay slider, what-if edge pruning
- LLM-written narratives (we use templates)
- Pattern injector UI (idea passed to evaluation: recall per laundering typology)
- Excel upload
- Rule: a new idea enters v1 only if it replaces something of equal cost, or the core (upload to PDF, deployed) is already working at the Week 5 checkpoint.
