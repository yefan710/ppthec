from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SpeakerFinding:
    line_no: int
    reason: str
    snippet: str


INTERNAL_METADATA_PATTERNS = [
    (re.compile(r"使用模板[:：]"), "leaks template selection metadata"),
    (re.compile(r"目标对象[:：]"), "leaks audience classification metadata"),
    (re.compile(r"语气[:：]"), "leaks tone classification metadata"),
    (re.compile(r"内容依据[:：]"), "leaks source-basis metadata"),
    (re.compile(r"fallback_artifacts", re.IGNORECASE), "leaks fallback artifact marker"),
    (re.compile(r"source_profile", re.IGNORECASE), "leaks source profile artifact name"),
    (re.compile(r"speaker_style_library", re.IGNORECASE), "leaks style-library artifact name"),
    (re.compile(r"提示词"), "leaks prompt-generation wording"),
    (re.compile(r"prompt", re.IGNORECASE), "leaks prompt-generation wording"),
]

MARKDOWN_PATTERNS = [
    (re.compile(r"^\s*#{1,6}\s+"), "contains markdown heading"),
    (re.compile(r"^\s*```"), "contains markdown code fence"),
    (re.compile(r"^\s*---\s*$"), "contains markdown front matter delimiter"),
    (re.compile(r"^\s*[-*]\s+\*\*.*\*\*"), "contains markdown bullet emphasis"),
]


def validate_speaker_script(path: Path) -> list[SpeakerFinding]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    findings: list[SpeakerFinding] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for pattern, reason in INTERNAL_METADATA_PATTERNS + MARKDOWN_PATTERNS:
            if pattern.search(line):
                findings.append(SpeakerFinding(line_no, reason, line.strip()[:240]))
    if len(text.strip()) < 200:
        findings.append(SpeakerFinding(0, "script is too short to be a deliverable speaking draft", ""))
    return findings
