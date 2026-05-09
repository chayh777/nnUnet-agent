from pathlib import Path


def test_example_config_files_exist():
    repo_root = Path(__file__).resolve().parents[2]
    expected = [
        "configs/remote.example.yaml",
        "configs/local.example.yaml",
    ]
    for rel_path in expected:
        assert (repo_root / rel_path).is_file(), f"missing file {rel_path}"
