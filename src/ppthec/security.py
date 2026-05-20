from __future__ import annotations

import re
from pathlib import Path


SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"),
    re.compile(r"(?i)xhs_cookie\s*=\s*[^#\s].+"),
    re.compile(r"(?i)(a1|xsec_token|user_xsec_token)\s*[:=]"),
    re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+"),
    re.compile(r"D:\\myvideo\\", re.IGNORECASE),
    re.compile(r"(?i)(chrome[_-]?profile[_-]?dir|chrome_profile)\s*[:=]\s*[A-Za-z]:\\"),
]

SECRET_FILENAMES = [
    re.compile(r"gdrive_token.*\.json$", re.IGNORECASE),
    re.compile(r"credentials.*\.json$", re.IGNORECASE),
    re.compile(r"cookies?.*\.(txt|json)$", re.IGNORECASE),
    re.compile(r"storage_state\.json$", re.IGNORECASE),
]

DEFAULT_SKIP_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".codex_py_logs",
    "runs",
    "data",
    "downloads",
    "notebooklm_outputs",
}


def scan_path(root: Path) -> list[tuple[Path, int, str]]:
    findings: list[tuple[Path, int, str]] = []
    for path in root.rglob("*"):
        if any(part in DEFAULT_SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        if any(pattern.search(path.name) for pattern in SECRET_FILENAMES):
            findings.append((path, 0, "secret-like filename should not be committed"))
            continue
        if path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for line_no, line in enumerate(text.splitlines(), start=1):
            if any(pattern.search(line) for pattern in SECRET_PATTERNS):
                findings.append((path, line_no, line.strip()[:240]))
    return findings
