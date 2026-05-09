# Stage 1 Bootstrap Mode B Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the minimum Stage 1 monorepo skeleton and SSH-based execution path so the project can verify remote Linux connectivity from the local Windows-controlled workflow.

**Architecture:** The repository is a research + prototype + skill monorepo. Stage 1 uses `SSHExecutor` as the default execution backend because the remote server cannot currently use Codex Remote Connections. The first milestone is not fingerprint extraction yet; it is a verified project skeleton plus a structured SSH execution result from the agreed remote project directory.

**Tech Stack:** Python 3, `src/` layout, pytest, SSH backend library to be chosen during implementation, Markdown docs, GitHub-based repository sync

---

## Planned File Structure

### Create

- `docs/execution_chain.md`
- `docs/superpowers/plans/2026-05-09-stage1-bootstrap-modeb.md`
- `README.md`
- `PROJECT_PLAN.md`
- `.gitignore`
- `pyproject.toml`
- `configs/remote.example.yaml`
- `configs/local.example.yaml`
- `src/nnunet_agent_planner/__init__.py`
- `src/nnunet_agent_planner/execution/__init__.py`
- `src/nnunet_agent_planner/execution/base.py`
- `src/nnunet_agent_planner/execution/result.py`
- `src/nnunet_agent_planner/execution/ssh_executor.py`
- `src/nnunet_agent_planner/execution/local_executor.py`
- `src/nnunet_agent_planner/experiments/__init__.py`
- `src/nnunet_agent_planner/experiments/remote_probe.py`
- `scripts/verify_remote_env.py`
- `tests/unit/test_execution_result.py`
- `tests/unit/test_executor_contract.py`
- `tests/unit/test_remote_probe.py`

### Modify

- `AGENTS.md`

### Responsibility Map

- `docs/execution_chain.md`: records the current design decision that `Mode B` is the default execution chain and defines the remote directory convention.
- `README.md`: gives new contributors the first-run view of the project and points them to Stage 1 constraints.
- `PROJECT_PLAN.md`: stable top-level project overview copied from the evolving planning narrative.
- `.gitignore`: protects secrets, medical image data, and heavy experiment outputs.
- `configs/*.example.yaml`: document local and remote configuration shape without committing real secrets.
- `execution/result.py`: defines the structured execution return type.
- `execution/base.py`: defines the executor contract used by upper layers.
- `execution/ssh_executor.py`: implements the current Stage 1 execution backend.
- `execution/local_executor.py`: future-compatible backend kept behind the same contract.
- `experiments/remote_probe.py`: project-safe probe helpers for remote environment verification.
- `scripts/verify_remote_env.py`: thin CLI entry point for the first verifiable milestone.
- `tests/unit/*`: lock the execution contract and remote probe behavior before wider nnU-Net integration.

### Task 1: Commit The Stage 1 Design Baseline

**Files:**
- Create: `README.md`
- Create: `PROJECT_PLAN.md`
- Create: `.gitignore`
- Modify: `AGENTS.md`

- [ ] **Step 1: Write the failing repository-structure check**

```python
from pathlib import Path


def test_stage1_repo_files_exist():
    expected = [
        "AGENTS.md",
        "README.md",
        "PROJECT_PLAN.md",
        ".gitignore",
    ]
    for rel_path in expected:
        assert Path(rel_path).exists(), f"missing {rel_path}"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/unit/test_repo_baseline.py::test_stage1_repo_files_exist -v`
Expected: FAIL because `README.md`, `PROJECT_PLAN.md`, or `.gitignore` does not yet exist.

- [ ] **Step 3: Write the minimal repository baseline files**

```markdown
# nnunet-agent-planner

Research + prototype + skill productization monorepo for evaluating LLM agents as nnU-Net experiment planners.

Current Stage 1 default:
- execution mode: `Mode B`
- executor backend: `SSHExecutor`
- first milestone: remote project-directory verification
```

```markdown
# Project Plan

This repository implements Stage 1 first:
1. build the monorepo skeleton
2. verify SSH-based remote execution
3. only then move to nnU-Net fingerprint and default plan operations
```

```gitignore
.env
.codex/
configs/remote.yaml
configs/local.yaml
nnUNet_raw/
nnUNet_preprocessed/
nnUNet_results/
*.nii.gz
*.pth
```

```markdown
## Repository Layout

Use these locations:

```text
docs/        project design, execution chain, research protocol
src/         deterministic tools and experiment code
skills/      final Skill-facing files only
knowledge/   nnU-Net planning knowledge
prompts/     experimental Agent prompts
schemas/     structured Agent output schemas
tests/       tests and small sanitized fixtures
scripts/     thin CLI wrappers around src/
experiments/ lightweight reports and metrics only
```
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_repo_baseline.py::test_stage1_repo_files_exist -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add AGENTS.md README.md PROJECT_PLAN.md .gitignore tests/unit/test_repo_baseline.py
git commit -m "docs: add stage1 repository baseline"
```

### Task 2: Add Example Configs For Mode B

**Files:**
- Create: `configs/remote.example.yaml`
- Create: `configs/local.example.yaml`
- Test: `tests/unit/test_config_examples_exist.py`

- [ ] **Step 1: Write the failing config presence test**

```python
from pathlib import Path


def test_modeb_config_examples_exist():
    assert Path("configs/remote.example.yaml").exists()
    assert Path("configs/local.example.yaml").exists()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/unit/test_config_examples_exist.py::test_modeb_config_examples_exist -v`
Expected: FAIL because the example config files do not yet exist.

- [ ] **Step 3: Write the minimal example configs**

```yaml
remote:
  host: your-server
  port: 22
  user: your-user
  repo_dir: ~/workspace/nnunet-agent-planner
  run_dir: ~/runs/nnunet-agent-planner
  python_bin: python
  nnunet_plan_cmd: nnUNetv2_plan_experiment
  dataset_root: /path/to/datasets
```

```yaml
local:
  project_root: D:/path/to/nnunet-agent-planner
  logs_dir: ./.local/logs
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_config_examples_exist.py::test_modeb_config_examples_exist -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add configs/remote.example.yaml configs/local.example.yaml tests/unit/test_config_examples_exist.py
git commit -m "config: add modeb example settings"
```

### Task 3: Define The Executor Result Type

**Files:**
- Create: `src/nnunet_agent_planner/__init__.py`
- Create: `src/nnunet_agent_planner/execution/__init__.py`
- Create: `src/nnunet_agent_planner/execution/result.py`
- Test: `tests/unit/test_execution_result.py`

- [ ] **Step 1: Write the failing result-type test**

```python
from nnunet_agent_planner.execution.result import ExecutionResult


def test_execution_result_ok_property():
    result = ExecutionResult(
        command="echo ok",
        exit_code=0,
        stdout="ok\n",
        stderr="",
        duration_sec=0.2,
    )
    assert result.ok is True
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/unit/test_execution_result.py::test_execution_result_ok_property -v`
Expected: FAIL with import error because `ExecutionResult` is not defined yet.

- [ ] **Step 3: Write the minimal implementation**

```python
from dataclasses import dataclass


@dataclass(slots=True)
class ExecutionResult:
    command: str
    exit_code: int
    stdout: str
    stderr: str
    duration_sec: float | None = None

    @property
    def ok(self) -> bool:
        return self.exit_code == 0
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_execution_result.py::test_execution_result_ok_property -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/nnunet_agent_planner/__init__.py src/nnunet_agent_planner/execution/__init__.py src/nnunet_agent_planner/execution/result.py tests/unit/test_execution_result.py
git commit -m "feat: add execution result type"
```

### Task 4: Define The Executor Contract

**Files:**
- Create: `src/nnunet_agent_planner/execution/base.py`
- Test: `tests/unit/test_executor_contract.py`

- [ ] **Step 1: Write the failing contract test**

```python
from inspect import signature

from nnunet_agent_planner.execution.base import Executor


def test_executor_run_signature():
    params = signature(Executor.run).parameters
    assert list(params) == ["self", "command", "timeout", "cwd", "env"]
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/unit/test_executor_contract.py::test_executor_run_signature -v`
Expected: FAIL because `Executor` does not yet exist.

- [ ] **Step 3: Write the minimal implementation**

```python
from abc import ABC, abstractmethod

from nnunet_agent_planner.execution.result import ExecutionResult


class Executor(ABC):
    @abstractmethod
    def run(
        self,
        command: str,
        timeout: int | None = None,
        cwd: str | None = None,
        env: dict[str, str] | None = None,
    ) -> ExecutionResult:
        raise NotImplementedError

    @abstractmethod
    def upload(self, local_path: str, remote_path: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def download(self, remote_path: str, local_path: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def exists(self, path: str) -> bool:
        raise NotImplementedError
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_executor_contract.py::test_executor_run_signature -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/nnunet_agent_planner/execution/base.py tests/unit/test_executor_contract.py
git commit -m "feat: define executor contract"
```

### Task 5: Add Remote Probe Helpers Before SSH Implementation

**Files:**
- Create: `src/nnunet_agent_planner/experiments/__init__.py`
- Create: `src/nnunet_agent_planner/experiments/remote_probe.py`
- Test: `tests/unit/test_remote_probe.py`

- [ ] **Step 1: Write the failing probe test**

```python
from nnunet_agent_planner.experiments.remote_probe import build_remote_probe_commands


def test_build_remote_probe_commands_uses_repo_and_run_dirs():
    commands = build_remote_probe_commands(
        repo_dir="~/workspace/nnunet-agent-planner",
        run_dir="~/runs/nnunet-agent-planner",
        dataset_root="/data/nnunet",
        python_bin="python",
        nnunet_plan_cmd="nnUNetv2_plan_experiment",
    )
    assert commands[0] == "test -d ~/workspace/nnunet-agent-planner"
    assert "python --version" in commands
    assert "command -v nnUNetv2_plan_experiment" in commands
    assert "mkdir -p ~/runs/nnunet-agent-planner" in commands
    assert "test -d /data/nnunet" in commands
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/unit/test_remote_probe.py::test_build_remote_probe_commands_uses_repo_and_run_dirs -v`
Expected: FAIL because the probe helper does not yet exist.

- [ ] **Step 3: Write the minimal implementation**

```python
def build_remote_probe_commands(
    repo_dir: str,
    run_dir: str,
    dataset_root: str,
    python_bin: str,
    nnunet_plan_cmd: str,
) -> list[str]:
    return [
        f"test -d {repo_dir}",
        f"cd {repo_dir} && {python_bin} --version",
        f"cd {repo_dir} && command -v {nnunet_plan_cmd}",
        f"mkdir -p {run_dir}",
        f"test -d {dataset_root}",
    ]
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_remote_probe.py::test_build_remote_probe_commands_uses_repo_and_run_dirs -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/nnunet_agent_planner/experiments/__init__.py src/nnunet_agent_planner/experiments/remote_probe.py tests/unit/test_remote_probe.py
git commit -m "feat: add remote probe helpers"
```

### Task 6: Implement SSHExecutor As The Stage 1 Default Backend

**Files:**
- Create: `src/nnunet_agent_planner/execution/ssh_executor.py`
- Create: `src/nnunet_agent_planner/execution/local_executor.py`
- Test: `tests/unit/test_ssh_executor.py`

- [ ] **Step 1: Write the failing SSH executor test**

```python
from nnunet_agent_planner.execution.ssh_executor import SSHExecutor


def test_ssh_executor_stores_connection_settings():
    executor = SSHExecutor(
        host="example.com",
        user="alice",
        port=22,
    )
    assert executor.host == "example.com"
    assert executor.user == "alice"
    assert executor.port == 22
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/unit/test_ssh_executor.py::test_ssh_executor_stores_connection_settings -v`
Expected: FAIL because `SSHExecutor` does not yet exist.

- [ ] **Step 3: Write the minimal implementation**

```python
from dataclasses import dataclass

from nnunet_agent_planner.execution.base import Executor
from nnunet_agent_planner.execution.result import ExecutionResult


@dataclass(slots=True)
class SSHExecutor(Executor):
    host: str
    user: str
    port: int = 22

    def run(
        self,
        command: str,
        timeout: int | None = None,
        cwd: str | None = None,
        env: dict[str, str] | None = None,
    ) -> ExecutionResult:
        raise NotImplementedError

    def upload(self, local_path: str, remote_path: str) -> None:
        raise NotImplementedError

    def download(self, remote_path: str, local_path: str) -> None:
        raise NotImplementedError

    def exists(self, path: str) -> bool:
        raise NotImplementedError


@dataclass(slots=True)
class LocalExecutor(Executor):
    def run(
        self,
        command: str,
        timeout: int | None = None,
        cwd: str | None = None,
        env: dict[str, str] | None = None,
    ) -> ExecutionResult:
        raise NotImplementedError

    def upload(self, local_path: str, remote_path: str) -> None:
        raise NotImplementedError

    def download(self, remote_path: str, local_path: str) -> None:
        raise NotImplementedError

    def exists(self, path: str) -> bool:
        raise NotImplementedError
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_ssh_executor.py::test_ssh_executor_stores_connection_settings -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add src/nnunet_agent_planner/execution/ssh_executor.py src/nnunet_agent_planner/execution/local_executor.py tests/unit/test_ssh_executor.py
git commit -m "feat: scaffold ssh executor backend"
```

### Task 7: Add The First Project-Level Remote Verification Entry Point

**Files:**
- Create: `scripts/verify_remote_env.py`
- Test: `tests/unit/test_verify_remote_env_script.py`

- [ ] **Step 1: Write the failing script-shape test**

```python
from pathlib import Path


def test_verify_remote_env_script_exists():
    assert Path("scripts/verify_remote_env.py").exists()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/unit/test_verify_remote_env_script.py::test_verify_remote_env_script_exists -v`
Expected: FAIL because the script does not yet exist.

- [ ] **Step 3: Write the minimal implementation**

```python
from nnunet_agent_planner.experiments.remote_probe import build_remote_probe_commands


def main() -> None:
    commands = build_remote_probe_commands(
        repo_dir="~/workspace/nnunet-agent-planner",
        run_dir="~/runs/nnunet-agent-planner",
        dataset_root="/path/to/datasets",
        python_bin="python",
        nnunet_plan_cmd="nnUNetv2_plan_experiment",
    )
    for command in commands:
        print(command)


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/unit/test_verify_remote_env_script.py::test_verify_remote_env_script_exists -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add scripts/verify_remote_env.py tests/unit/test_verify_remote_env_script.py
git commit -m "feat: add remote verification script"
```

### Task 8: Self-Review And Milestone Validation

**Files:**
- Modify: `docs/superpowers/plans/2026-05-09-stage1-bootstrap-modeb.md`

- [ ] **Step 1: Run focused unit tests**

Run: `pytest tests/unit/test_repo_baseline.py tests/unit/test_config_examples_exist.py tests/unit/test_execution_result.py tests/unit/test_executor_contract.py tests/unit/test_remote_probe.py tests/unit/test_ssh_executor.py tests/unit/test_verify_remote_env_script.py -v`
Expected: PASS

- [ ] **Step 2: Run the script locally to verify the emitted remote probe commands**

Run: `python scripts/verify_remote_env.py`
Expected:

```text
test -d ~/workspace/nnunet-agent-planner
cd ~/workspace/nnunet-agent-planner && python --version
cd ~/workspace/nnunet-agent-planner && command -v nnUNetv2_plan_experiment
mkdir -p ~/runs/nnunet-agent-planner
test -d /path/to/datasets
```

- [ ] **Step 3: Push the repository and clone it on the remote host**

Run:

```bash
git push origin main
ssh <user>@<host> "mkdir -p ~/workspace && cd ~/workspace && git clone <repo-url> nnunet-agent-planner"
```

Expected:

```text
Cloning into 'nnunet-agent-planner'...
```

- [ ] **Step 4: Execute the first remote verification manually**

Run:

```bash
ssh <user>@<host> "cd ~/workspace/nnunet-agent-planner && python --version && command -v nnUNetv2_plan_experiment && mkdir -p ~/runs/nnunet-agent-planner && test -d /path/to/datasets"
```

Expected:

```text
Python 3.x.x
/path/to/nnUNetv2_plan_experiment
```

with exit status `0`.

- [ ] **Step 5: Commit**

```bash
git add .
git commit -m "chore: complete stage1 modeb bootstrap"
```

## Self-Review

- Spec coverage: this plan covers the default `Mode B` decision, the remote directory convention, the repository bootstrap, the executor contract, the first SSH backend scaffold, and the first project-level remote verification milestone.
- Placeholder scan: remaining placeholders are limited to user-specific values such as `<user>`, `<host>`, `<repo-url>`, and `/path/to/datasets`, which cannot be resolved inside the current repository and must be filled from the user's actual environment during execution.
- Type consistency: `ExecutionResult`, `Executor`, `SSHExecutor`, and the remote probe helper use consistent names across tasks.
