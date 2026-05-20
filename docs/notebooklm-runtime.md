# NotebookLM Runtime

NotebookLM automation needs a logged-in browser and a local auth cache. This repo does not ship either.

Recommended runtime variables:

```env
NOTEBOOKLM_SOURCE_UPLOAD_MODE=file
NOTEBOOKLM_CDP_PORT=9223
NOTEBOOKLM_CHROME_PROFILE_DIR=./.chrome-profile
NOTEBOOKLM_STYLE_LIBRARY_DIR=./templates
```

Recommended batch defaults:

```text
ingest_workers=2
generation_workers=2
poll_workers=1
export_workers=1
max_active_deck_jobs=12
submit_min_interval_sec=10
```

## Failure Rules

- `daily Slides limit`: stop new submissions, keep polling/exporting existing decks.
- `rate limit` or `UserDisplayableError`: back off; do not loop aggressively.
- `INVALID_ARGUMENT` during notebook creation: retry with a short safe title.
- missing Part A/B: resubmit only the missing part.
- export timeout: retry export only.
- speaker script contains prompt/markdown/internal metadata: regenerate or clean the script; do not deliver it.
