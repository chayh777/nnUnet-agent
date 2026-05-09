from shlex import quote

from nnunet_agent_planner.experiments.remote_probe import build_remote_probe_commands


def test_build_remote_probe_commands_uses_repo_and_run_dirs():
    commands = build_remote_probe_commands(
        repo_dir="~/workspace/nnunet-agent-planner",
        run_dir="~/runs/nnunet-agent-planner",
        dataset_root="/data/nnunet",
        python_bin="python",
        nnunet_plan_cmd="nnUNetv2_plan_experiment",
    )

    assert commands == [
        "test -d ~/workspace/nnunet-agent-planner",
        "cd ~/workspace/nnunet-agent-planner && python --version",
        "cd ~/workspace/nnunet-agent-planner && command -v nnUNetv2_plan_experiment",
        "mkdir -p ~/runs/nnunet-agent-planner",
        "test -d /data/nnunet",
    ]


def test_build_remote_probe_commands_quotes_shell_values_with_spaces():
    repo_remainder = "workspace/nnunet agent planner"
    run_remainder = "runs/nnunet agent planner"

    commands = build_remote_probe_commands(
        repo_dir=f"~/{repo_remainder}",
        run_dir=f"~/{run_remainder}",
        dataset_root="/data/nnunet raw",
        python_bin="/opt/python builds/3.11/bin/python3",
        nnunet_plan_cmd="/opt/nnunet tools/nnUNetv2_plan_experiment",
    )

    assert commands == [
        f"test -d ~/{quote(repo_remainder)}",
        f"cd ~/{quote(repo_remainder)} && {quote('/opt/python builds/3.11/bin/python3')} --version",
        f"cd ~/{quote(repo_remainder)} && command -v {quote('/opt/nnunet tools/nnUNetv2_plan_experiment')}",
        f"mkdir -p ~/{quote(run_remainder)}",
        f"test -d {quote('/data/nnunet raw')}",
    ]


def test_build_remote_probe_commands_quotes_shell_metacharacters():
    repo_remainder = "workspace/nnunet 'agent'\nplanner"
    run_remainder = "runs/nnunet $(agent);planner"
    dataset_root = "/data/nnunet $(raw)\nset"
    python_bin = "/opt/python builds/bin/python3 -s"
    nnunet_plan_cmd = "nnUNetv2_plan_experiment; printf hacked"

    commands = build_remote_probe_commands(
        repo_dir=f"~/{repo_remainder}",
        run_dir=f"~/{run_remainder}",
        dataset_root=dataset_root,
        python_bin=python_bin,
        nnunet_plan_cmd=nnunet_plan_cmd,
    )

    assert commands == [
        f"test -d ~/{quote(repo_remainder)}",
        f"cd ~/{quote(repo_remainder)} && {quote(python_bin)} --version",
        f"cd ~/{quote(repo_remainder)} && command -v {quote(nnunet_plan_cmd)}",
        f"mkdir -p ~/{quote(run_remainder)}",
        f"test -d {quote(dataset_root)}",
    ]
