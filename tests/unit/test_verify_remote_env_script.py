import importlib.util
from pathlib import Path
import subprocess
import sys


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = REPO_ROOT / "scripts" / "verify_remote_env.py"


def test_verify_remote_env_script_exists():
    assert SCRIPT_PATH.is_file()


def test_verify_remote_env_script_import_has_no_sys_path_side_effect():
    sys_path_before = list(sys.path)
    module_name = "test_verify_remote_env_script_module"
    spec = importlib.util.spec_from_file_location(module_name, SCRIPT_PATH)

    assert spec is not None
    assert spec.loader is not None

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert sys.path == sys_path_before


def test_verify_remote_env_script_uses_spec_dataset_placeholder():
    completed = subprocess.run(
        [sys.executable, str(SCRIPT_PATH)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert completed.returncode == 0
    assert "/path/to/datasets" in completed.stdout
