# Input schema (v0, DRAFT: confirm with Deepshika)

CSV, UTF-8, header row. Cap: 50,000 rows (revisit after measuring memory).
The loader renames raw IBM column names to the clean names below; the website only knows the clean names.

| column | type | required | notes |
|---|---|---|---|
| timestamp | datetime, YYYY-MM-DD HH:MM | yes | the server sorts by time |
| from_bank | string | yes | sender's bank |
| from_account | string | yes | sender |
| to_bank | string | yes | receiver's bank |
| to_account | string | yes | receiver |
| amount_received | number greater than 0 | yes | |
| receiving_currency | string | yes | unseen values: warn, do not fail |
| amount_paid | number greater than 0 | yes | |
| payment_currency | string | yes | unseen values: warn, do not fail |
| payment_format | string | yes | unseen values: warn, do not fail |
| is_laundering | 0 or 1 | no | never used for scoring |

## Validation rules
- Errors (block the upload): not a CSV, empty file, missing required column, unparseable timestamp, non-numeric or non-positive amount. Each error names the column and the row.
- Warnings (do not block): unseen categorical values, extra columns (ignored), duplicate rows.
- Rows are sorted by timestamp by the server before scoring.

## To confirm with Deepshika
- The raw-to-clean column mapping (the raw IBM file has two columns both named "Account", and timestamps in a format like 2022/09/01 00:20).
- Which columns the models actually use.
- Example row (fill in from the real sample file).
