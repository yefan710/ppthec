# Architecture

PPTHEC separates reusable workflow logic from private runtime state.

```text
collector/exporter
  -> local note folders
  -> ppthec prepare-inputs
  -> NotebookLM automation repo
  -> slide deck export
  -> merged PDF
  -> optional speaker script
```

## Components

- Collector adapter: any tool that exports one folder per note with images or a source PDF.
- Input builder: converts note folders to `source_material.pdf` plus `batch_requirements.txt`.
- Prompt library: `templates/jiaowu` and `templates/yihu` define scenario boundaries.
- NotebookLM runner: external automation that creates notebooks, uploads source PDFs, submits Part A/B prompts, polls, exports, and merges.
- Speaker-script generator: optional post-PDF step that writes teacher-ready scripts and must pass `validate-speaker-script` before delivery.
- State directory: local `runs/`, ignored by git.

## Why This Repo Is Not a Full Clone

The production machine contains browser profiles, cookies, API keys, raw copyrighted images, NotebookLM IDs, and local paths. Those must not be published. This starter keeps only the reusable contract.
