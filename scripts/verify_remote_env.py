from pathlib import Path
import sys


def _build_remote_probe_commands(**kwargs: str) -> list[str]:
    repo_root = Path(__file__).resolve().parents[1]
    src_path = str(repo_root / "src")
    added_to_sys_path = False

    if src_path not in sys.path:
        sys.path.insert(0, src_path)
        added_to_sys_path = True

    try:
        from nnunet_agent_planner.experiments.remote_probe import build_remote_probe_commands
    finally:
        if added_to_sys_path:
            sys.path.remove(src_path)

    return build_remote_probe_commands(**kwargs)


def main() -> int:
    commands = _build_remote_probe_commands(
        repo_dir="~/workspace/nnunet-agent-planner",
        run_dir="~/runs/nnunet-agent-planner",
        dataset_root="/path/to/datasets",
        python_bin="python",
        nnunet_plan_cmd="nnUNetv2_plan_experiment",
    )

    for command in commands:
        print(command)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
