from shlex import quote


def _quote_posix_shell_token(value: str) -> str:
    """Quote a string for use as a single POSIX shell token."""

    if value == "~":
        return value

    if value.startswith("~/"):
        return f"~/{quote(value[2:])}"

    return quote(value)


def build_remote_probe_commands(
    repo_dir: str,
    run_dir: str,
    dataset_root: str,
    python_bin: str,
    nnunet_plan_cmd: str,
) -> list[str]:
    """Return ordered POSIX shell commands for Stage 1 remote verification.

    The returned command strings are intended to run on the remote Linux host
    in Mode B, in this order: verify the repository directory exists, check the
    Python version from that repository directory, confirm the nnU-Net planning
    command is available from that repository directory, ensure the run
    directory exists, and verify the configured dataset root exists. Each
    interpolated path or command value is escaped for POSIX shell usage and the
    list order is part of the function contract.
    """

    escaped_repo_dir = _quote_posix_shell_token(repo_dir)
    escaped_run_dir = _quote_posix_shell_token(run_dir)
    escaped_dataset_root = _quote_posix_shell_token(dataset_root)
    escaped_python_bin = _quote_posix_shell_token(python_bin)
    escaped_nnunet_plan_cmd = _quote_posix_shell_token(nnunet_plan_cmd)

    return [
        f"test -d {escaped_repo_dir}",
        f"cd {escaped_repo_dir} && {escaped_python_bin} --version",
        f"cd {escaped_repo_dir} && command -v {escaped_nnunet_plan_cmd}",
        f"mkdir -p {escaped_run_dir}",
        f"test -d {escaped_dataset_root}",
    ]
