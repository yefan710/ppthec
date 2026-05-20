# Agent Rules

- Do not commit `.env`, cookies, auth caches, Chrome profiles, Google tokens, real note data, generated PDFs, or run logs.
- Keep reusable workflow logic separate from local machine state.
- Prefer explicit `--library-type jiaowu` or `--library-type yihu` over automatic guessing.
- Treat visual-profile failure as fail-closed when the downstream PPT quality depends on it.
- Never retry NotebookLM slide generation aggressively after daily limit or rate-limit messages.
- Python scripts should be deterministic and safe on sample folders.
