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
