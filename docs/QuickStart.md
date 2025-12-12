# QuickStart — Atomic Context Index (Windows)

Active ripple: C:\Users\cardi\Git\data\active_ripple
Logs: C:\Users\cardi\Git\data\logs

1) Status
powershell -ExecutionPolicy Bypass -File C:\Users\cardi\Git\data\active_ripple\tools\status.ps1

2) Query examples
python C:\Users\cardi\Git\data\active_ripple\tools\query_fts.py --text paradox --limit 5
python C:\Users\cardi\Git\data\active_ripple\tools\query_fts.py --author user --tag atomic_note --limit 5

3) Sample JSONL (redacted)
powershell -ExecutionPolicy Bypass -File C:\Users\cardi\Git\data\active_ripple\tools\sample_jsonl.ps1 -File "C:\Users\cardi\Downloads\processing_2025-08-25\processed\atomic_notes.jsonl" -Mode head -N 20

4) Run delta indexer now
powershell -ExecutionPolicy Bypass -File C:\Users\cardi\Git\data\active_ripple\jobs\run_delta_index.ps1

5) SLO check
powershell -ExecutionPolicy Bypass -File C:\Users\cardi\Git\data\active_ripple\tools\test_slo.ps1

Rollback: Delete C:\Users\cardi\Git\data\active_ripple\catalog\* and C:\Users\cardi\Git\data\active_ripple\fts\* (inputs untouched).
