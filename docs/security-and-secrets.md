# Security And Secrets

Never commit:

- `.env`
- cookies or browser storage
- Chrome profiles
- Google credentials and tokens
- NotebookLM auth files
- Xiaohongshu cookies or note exports
- generated PDFs/PPTs
- `runs/`, `data/`, `downloads/`
- `state.json`, `batch_state.json`, logs
- local machine paths

Run before commit:

```powershell
ppthec scan-secrets .
git status --ignored -s
```

If you need to share a bug report, redact:

- notebook IDs
- source IDs
- artifact IDs
- account email addresses
- raw note titles if they are private

## Speaker Script Delivery Hygiene

Generated speaking scripts can also leak internal workflow state. Do not deliver scripts that contain:

- prompt text or model instructions
- template IDs
- `source_profile`, `fallback_artifacts`, or run-folder names
- markdown fences, markdown headings, or front matter
- debug notes about audience classification or tone selection

Run:

```powershell
ppthec validate-speaker-script path\to\speaker_script.txt
```
