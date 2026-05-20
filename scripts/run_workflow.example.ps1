param(
    [Parameter(Mandatory=$true)][string]$NotebookLmRepo,
    [Parameter(Mandatory=$true)][string]$InputDir,
    [Parameter(Mandatory=$true)][string]$OutputDir,
    [ValidateSet("jiaowu", "yihu")][string]$LibraryType = "jiaowu",
    [switch]$GenerateSpeakerScript
)

$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
$env:NOTEBOOKLM_SOURCE_UPLOAD_MODE = "file"
$env:NOTEBOOKLM_STYLE_LIBRARY_DIR = (Resolve-Path ".\templates").Path

Push-Location $NotebookLmRepo
try {
    python batch_pipeline.py `
        --parent-dir $InputDir `
        --output-dir $OutputDir `
        --library-type $LibraryType `
        --skip-pptx `
        --skip-speaker-script `
        --ingest-workers 2 `
        --generation-workers 2 `
        --export-workers 1 `
        --use-base-export-profile `
        --max-active-deck-jobs 12 `
        --submit-min-interval-sec 10
}
finally {
    Pop-Location
}

if ($GenerateSpeakerScript) {
    Get-ChildItem -Path $OutputDir -Filter "*_speaker_script.txt" -Recurse | ForEach-Object {
        python -m ppthec.cli validate-speaker-script $_.FullName
        if ($LASTEXITCODE -ne 0) {
            throw "Speaker script validation failed: $($_.FullName)"
        }
    }
}
