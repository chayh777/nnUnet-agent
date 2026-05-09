# Local-to-Remote Execution Chain Design

## Status

Current default mode is `Mode B: Local Agent + SSHExecutor`.

`Mode A: Codex Remote Connections + LocalExecutor` is not the current default because the remote Linux server cannot yet use the VPN path required for Codex Remote Connections. The design still keeps a `LocalExecutor` extension point for future migration, but Stage 1 must assume SSH-based execution.

## Design Goal

The local Windows machine is the control plane. It hosts the Git repository, runs Codex, generates Agent plans, and analyzes structured outputs.

The remote Linux server is the execution plane. It owns the Python environment, CUDA, PyTorch, nnU-Net installation, medical image datasets, and all heavy experiment runs.

The execution chain must let the Agent trigger deterministic nnU-Net operations on Linux without exposing arbitrary shell execution as a first-class planning interface.

## Default Execution Path

```text
Local Windows Codex / Agent
        |
        v
SSHExecutor
        |
        v
Remote Linux project directory
        |
        v
nnU-Net atomic operations
        |
        v
fingerprint / default plan / logs / metrics
        |
        v
Local Agent analysis and planning
```

## Default Remote Directory Convention

Stage 1 adopts Scheme B: separate repository and runtime directories.

```text
repo_dir: ~/workspace/nnunet-agent-planner
run_dir: ~/runs/nnunet-agent-planner
```

Rationale:

- `repo_dir` stores the Git checkout, scripts, parsers, schemas, prompts, and tests.
- `run_dir` stores lightweight runtime outputs controlled by this project, such as dry-run summaries and smoke-test metadata.
- Large nnU-Net artifacts remain outside the repository and outside Git.

Recommended remote storage split:

```text
Repository code:
  ~/workspace/nnunet-agent-planner

Project runtime summaries:
  ~/runs/nnunet-agent-planner

nnU-Net data and heavy outputs:
  <server-specific nnUNet_raw path>
  <server-specific nnUNet_preprocessed path>
  <server-specific nnUNet_results path>
```

## Stage 1 Verification Target

The first verifiable Stage 1 milestone is:

```text
After the repository skeleton is created locally and pushed to GitHub,
the user clones it to the remote Linux server.
Then SSHExecutor enters the configured repo_dir and verifies:
1. Python is available
2. nnU-Net CLI is available
3. configured dataset path exists
4. run_dir exists or can be created
```

This milestone intentionally stops before fingerprint extraction or planning. The goal is to validate the project skeleton plus the local-to-remote execution chain with the smallest useful surface area.

## Executor Abstraction

Even though Stage 1 defaults to SSH, the codebase should still define a unified executor interface so later migration does not change the upper layers.

Planned package layout:

```text
src/nnunet_agent_planner/execution/
  base.py
  result.py
  ssh_executor.py
  local_executor.py
```

Meaning:

- `SSHExecutor` is the current production path for Stage 1.
- `LocalExecutor` is a future-compatible backend for the day Codex Remote Connections becomes usable.
- upper layers depend on the abstract executor contract, not on SSH specifics.

## Controlled nnU-Net Operations

The Agent should not assemble arbitrary shell commands as its planning primitive.

Instead, the project should expose white-listed nnU-Net atomic operations, for example:

```text
extract_fingerprint
generate_default_plan
run_plan_and_preprocess
run_smoke_training
parse_training_logs
evaluate_results
```

These operations receive validated inputs and use the executor backend to run deterministic commands on Linux.

## Safety Boundary

Stage 1 must enforce these rules:

```text
1. Agent-facing planning logic does not execute arbitrary shell.
2. High-risk destructive commands require explicit human approval.
3. SSH credentials, hostnames, tokens, and keys are never committed.
4. Medical image data and heavy artifacts are never committed.
5. Every remote execution returns structured stdout, stderr, exit_code, and timing.
```

## Near-Term Consequence For Repository Design

Because `Mode B` is the current default, the initial monorepo skeleton should prioritize:

```text
1. execution/base.py
2. execution/result.py
3. execution/ssh_executor.py
4. configs/remote.example.yaml
5. docs/execution_chain.md
6. a project-level remote environment verification script
```

Only after this verification path works should the project move on to:

```text
nnU-Net fingerprint op
default plan op
parsers
agent plan schema
plan checker
plan comparator
```
