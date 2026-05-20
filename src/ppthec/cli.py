from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

from dotenv import load_dotenv

from .pdf import collect_images, images_to_pdf, safe_stem
from .security import scan_path
from .speaker import validate_speaker_script


def build_batch_requirements(library_type: str) -> str:
    if library_type == "yihu":
        return "\n".join(
            [
                "素材类型：医护、护理、健康教育、患者宣教或临床培训。",
                "提示词库：必须使用 yihu。",
                "场景边界：保持医护/健康教育受众，不得改写成学校教务、主题班会或教师培训内容。",
                "内容边界：保留医学术语、风险提示、护理步骤、健康宣教边界和专业表达。",
            ]
        )
    return "\n".join(
        [
            "素材类型：教务、家长会、主题班会、心理课、公开课或教师同行资源分享。",
            "提示词库：必须使用 jiaowu。",
            "场景边界：保持教育、班主任、家校沟通、学生成长或课堂活动场景。",
            "内容边界：不得改写成护理查房、医学培训、患者宣教或医院内容。",
        ]
    )


def prepare_inputs(args: argparse.Namespace) -> int:
    source_dir = Path(args.source_dir).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()
    if not source_dir.exists():
        raise FileNotFoundError(f"source directory does not exist: {source_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)

    manifest: list[dict[str, str]] = []
    for note_dir in sorted(path for path in source_dir.iterdir() if path.is_dir()):
        target_name = safe_stem(note_dir.name)
        target_dir = output_dir / target_name
        target_dir.mkdir(parents=True, exist_ok=True)

        existing_pdf = note_dir / "source_material.pdf"
        target_pdf = target_dir / "source_material.pdf"
        if existing_pdf.exists():
            shutil.copy2(existing_pdf, target_pdf)
            source_kind = "existing_pdf"
        else:
            images = collect_images(note_dir)
            images_to_pdf(images, target_pdf)
            source_kind = "images"

        requirements = target_dir / "batch_requirements.txt"
        requirements.write_text(build_batch_requirements(args.library_type), encoding="utf-8")

        item = {
            "title": note_dir.name,
            "safe_title": target_name,
            "source_dir": note_dir.name,
            "input_dir": target_name,
            "source_kind": source_kind,
            "library_type": args.library_type,
        }
        (target_dir / "manifest.json").write_text(json.dumps(item, ensure_ascii=False, indent=2), encoding="utf-8")
        manifest.append(item)

    (output_dir / "batch_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"prepared {len(manifest)} input folder(s): {output_dir}")
    return 0


def doctor(_: argparse.Namespace) -> int:
    load_dotenv()
    checks = {
        "NOTEBOOKLM_SOURCE_UPLOAD_MODE": os.getenv("NOTEBOOKLM_SOURCE_UPLOAD_MODE", "file"),
        "NOTEBOOKLM_CDP_PORT": os.getenv("NOTEBOOKLM_CDP_PORT", "9223"),
        "NOTEBOOKLM_STYLE_LIBRARY_DIR": os.getenv("NOTEBOOKLM_STYLE_LIBRARY_DIR") or os.getenv("PPTHEC_STYLE_LIBRARY_DIR", "./templates"),
    }
    print(json.dumps(checks, ensure_ascii=False, indent=2))

    for command in ("python", "nlm"):
        result = subprocess.run([command, "--version"], capture_output=True, text=True, check=False)
        status = "ok" if result.returncode == 0 else "missing"
        print(f"{command}: {status}")
    return 0


def scan_secrets(args: argparse.Namespace) -> int:
    root = Path(args.path).expanduser().resolve()
    findings = scan_path(root)
    if not findings:
        print(f"no obvious secrets found under {root}")
        return 0
    for path, line_no, snippet in findings:
        print(f"{path}:{line_no}: {snippet}")
    return 2


def validate_speaker(args: argparse.Namespace) -> int:
    path = Path(args.path).expanduser().resolve()
    findings = validate_speaker_script(path)
    if not findings:
        print(f"speaker script is deliverable-safe: {path}")
        return 0
    for finding in findings:
        print(f"{path}:{finding.line_no}: {finding.reason}: {finding.snippet}")
    return 2


def main() -> int:
    parser = argparse.ArgumentParser(description="PPTHEC sanitized PPT workflow helper")
    subparsers = parser.add_subparsers(dest="command", required=True)

    prepare = subparsers.add_parser("prepare-inputs", help="Build NotebookLM input folders from local note folders")
    prepare.add_argument("--source-dir", required=True)
    prepare.add_argument("--output-dir", required=True)
    prepare.add_argument("--library-type", choices=["jiaowu", "yihu"], default="jiaowu")
    prepare.set_defaults(func=prepare_inputs)

    doctor_parser = subparsers.add_parser("doctor", help="Check local runtime configuration")
    doctor_parser.set_defaults(func=doctor)

    scan = subparsers.add_parser("scan-secrets", help="Scan a folder for obvious secrets/local paths")
    scan.add_argument("path", nargs="?", default=".")
    scan.set_defaults(func=scan_secrets)

    speaker = subparsers.add_parser("validate-speaker-script", help="Check that a generated speaker script is final-deliverable text")
    speaker.add_argument("path")
    speaker.set_defaults(func=validate_speaker)

    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
