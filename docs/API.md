# API (v1 draft)

Base rules
- JSON unless stated. Errors use `{"detail": "..."}` or, for validation, `{"errors": [{"column": "...", "row": 5, "message": "..."}]}`.
- Uploads expire after a set time (proposal: 1 hour); expired uploads return 410.
- Upload ids are random strings (for example `u_8f3a91`).

## GET /health
Returns `{"status": "ok", "models": {"supervised": "v1", "unsupervised": "v1"}}`.

## GET /template
Returns the template CSV (header row plus one example row) as `text/csv`.

## POST /uploads
Multipart form with one file field `file`. Validates the CSV, computes features in time order, scores every row.
- 200: `{"upload_id": "u_8f3a91", "status": "ready", "rows": 12000, "date_range": ["2022-09-01", "2022-09-10"], "warnings": ["payment_format 'Wire2' not seen in training"]}`
- 202: `{"upload_id": "u_8f3a91", "status": "processing"}` (slower files; poll GET /uploads/{id})
- 413: file too large or too many rows. 415: not a CSV.
- 422: `{"errors": [{"column": "timestamp", "row": 5, "message": "Could not parse '2022-13-45'"}]}`

## GET /uploads/{id}
Status and summary: `{"upload_id": "u_8f3a91", "status": "ready", "rows": 12000, "flagged_count": 120, "model": {"name": "xgboost", "version": "v1"}, "expires_at": "..."}`. 404 unknown id, 410 expired.

## GET /uploads/{id}/transactions
Query: `model=supervised|unsupervised` (default supervised), `sort=score_desc|score_asc|time`, `min_score=0.0`, `limit=50` (max 500), `offset=0`.
200: `{"total": 12000, "items": [{"row_id": 17, "timestamp": "2022-09-01 00:20", "from_account": "A1", "to_account": "B2", "amount_paid": 4800.0, "payment_currency": "USD", "score": 0.97, "rank": 1, "model": "supervised"}]}`

## GET /uploads/{id}/transactions/{row_id}
Detail with top reasons, computed on demand.
200: `{"row_id": 17, "score": 0.97, "rank": 1, "percentile": 99.99, "reasons": [{"feature": "repeated_pair_count", "phrase": "...", "contribution": 0.31}], "sender_history": {"previous_transactions": 12}}`
404 unknown row.

## GET /uploads/{id}/accounts/{account}
Query: `hops=1`, `max_nodes=50`.
200: `{"account": "A1", "in_degree": 3, "out_degree": 9, "total_sent": 51000.0, "total_received": 12000.0, "graph": {"nodes": [{"id": "A1"}], "edges": [{"from": "A1", "to": "B2", "timestamp": "...", "amount": 4800.0, "row_id": 17}], "truncated": false}}`

## GET /uploads/{id}/report
The PDF report (`application/pdf`): summary, model and version, top flagged with reasons, case summary, limitations. 409 if not ready.

## GET /uploads/{id}/export
The scored CSV (`text/csv`): the uploaded columns plus `score`, `rank`, `model`.

## GET /methodology
`{"content": "...", "evaluation": { ...contents of results/evaluation.json... }}`
