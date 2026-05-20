from pathlib import Path

from ppthec.speaker import validate_speaker_script


def test_validate_speaker_script_blocks_internal_metadata(tmp_path: Path) -> None:
    script = tmp_path / "speaker_script.txt"
    script.write_text(
        "使用模板：parent_meeting_junior_middle\n"
        "内容依据：fallback_artifacts\n"
        "# 发言稿\n",
        encoding="utf-8",
    )

    findings = validate_speaker_script(script)

    assert len(findings) >= 3


def test_validate_speaker_script_accepts_plain_deliverable_text(tmp_path: Path) -> None:
    script = tmp_path / "speaker_script.txt"
    script.write_text(
        "各位家长，大家好。今天我们坐在一起，不是为了简单讨论一次考试分数，"
        "而是想借这次阶段性反馈，看见孩子最近的学习状态、习惯变化和接下来可以一起用力的方向。"
        "这段时间，孩子们有进步，也会有反复。作为老师，我更希望我们用具体方法帮助孩子把节奏稳下来。"
        "接下来，我会从课堂状态、作业习惯和家校配合三个方面展开，尽量讲得具体一点，方便大家回家后能直接用起来。"
        "最后也想请大家记住，真正有效的陪伴不是替孩子完成任务，而是在关键节点给孩子清楚的边界、稳定的支持和可执行的方法。",
        encoding="utf-8",
    )

    findings = validate_speaker_script(script)

    assert findings == []
