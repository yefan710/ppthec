# Workflow

## 1. Export Source Notes

Use your own collector or manual export. Create one folder per note:

```text
local_notes/
  note-a/
    01.png
    02.png
  note-b/
    source_material.pdf
```

Do not commit these folders.

## 2. Prepare NotebookLM Inputs

```powershell
ppthec prepare-inputs --source-dir local_notes --output-dir runs/batch/notebooklm_inputs --library-type jiaowu
```

Output:

```text
runs/batch/notebooklm_inputs/
  note-a/
    source_material.pdf
    batch_requirements.txt
    manifest.json
```

## 3. Visual Profile

If enabled in your NotebookLM runner, send sampled source images/PDF pages to an OpenAI-compatible vision model and save `source_profile.json`.

Fail closed when this profile is required for visual quality.

## 4. Generate Prompts

The runner combines:

- `templates/<library>/dynamic_visual.md`
- `batch_requirements.txt`
- `source_profile.json`

Then it asks NotebookLM to produce `template_response.txt` and splits it into:

- `deck_prompt_part_1.txt`
- `deck_prompt_part_2.txt`

## 5. Submit Slide Decks

Submit Part A and Part B to NotebookLM. Track every successful submission with:

- part index
- submitted time
- artifact ID
- source IDs

## 6. Poll And Export

Only export when both Part A and Part B are completed. Merge exported PDFs in Part order.

If export times out, retry export only. Do not recreate notebooks or decks.

## 7. Generate Speaker Script

This is an optional but first-class delivery step. Run it after the final merged PDF exists, because the script must match the actual generated PPT pages, not only the original source note.

Recommended input:

- final merged PDF or extracted page text
- `source_profile.json`
- `ppt_type`, `target_audience`, and `student_grade`
- a speaker-script style library for the selected domain

Required output:

```text
final_output/
  note-a.pdf
  note-a_speaker_script.txt
  note-a_speaker_script.docx
```

Internal drafts such as `speaker_script_draft.md` may exist inside ignored run folders, but they must not be copied to the final delivery directory.

Before delivery, validate the final plain-text script:

```powershell
ppthec validate-speaker-script runs/batch/final_output/note-a_speaker_script.txt
```

The final script must be teacher-ready. It must not contain prompt text, template names, markdown syntax, `fallback_artifacts`, `source_profile`, or other engineering metadata.
