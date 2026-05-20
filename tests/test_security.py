from pathlib import Path

from ppthec.security import scan_path


def test_scan_detects_local_path(tmp_path: Path) -> None:
    sample = tmp_path / "note.txt"
    sample.write_text("path=" + "D:" + "\\myvideo\\notebooklm\\secret", encoding="utf-8")

    findings = scan_path(tmp_path)

    assert findings


def test_scan_allows_empty_example_cookie(tmp_path: Path) -> None:
    sample = tmp_path / ".env.example"
    sample.write_text("XHS_" + "COOKIE=\nNOTEBOOKLM_CHROME_PROFILE_DIR=./.chrome-profile\n", encoding="utf-8")

    findings = scan_path(tmp_path)

    assert findings == []
