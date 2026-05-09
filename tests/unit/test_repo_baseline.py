from pathlib import Path


def test_stage1_repo_files_exist():
    repo_root = Path(__file__).resolve().parents[2]
    expected = [
        "AGENTS.md",
        "README.md",
        "PROJECT_PLAN.md",
        ".gitignore",
    ]
    for rel_path in expected:
        assert (repo_root / rel_path).exists(), f"missing {rel_path}"
