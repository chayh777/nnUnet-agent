# Local-to-Remote Execution Chain Design

## Status

Current default mode is `Mode B: Local Agent + SSHExecutor`.

`Mode A: Codex Remote Connections + LocalExecutor` is not the current default because the remote Linux server cannot yet use the VPN path required for Codex Remote Connections. The design still keeps a `LocalExecutor` extension point for future migration, but Stage 1 must assume SSH-based execution.

The current real environment adds one more execution hop after SSH:

```text
SSH to Linux host
-> docker exec into the working container
-> run project commands inside the container repo
```

## Design Goal

The local Windows machine is the control plane. It hosts the Git repository, runs Codex, generates Agent plans, and analyzes structured outputs.

The remote Linux server is the transport layer. In the current environment, the practical execution plane is a Docker container running on that server. The container owns the project checkout, Python environment, CUDA-facing runtime, and future nnU-Net installation.

The execution chain must let the Agent trigger deterministic nnU-Net operations in that container without exposing arbitrary shell execution as a first-class planning interface.

## Default Execution Path

```text
Local Windows Codex / Agent
        |
        v
SSHExecutor
        |
        v
Remote Linux host shell
        |
        v
docker exec wrapper
        |
        v
Container project directory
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

## Current Environment Shape

The committed repository should stay generic, but the current environment shape is:

```text
1. connect to a Linux host over SSH
2. enter a named Docker container
3. execute commands inside the container checkout
```

This means the effective executor design for this project is not a broad "works on every SSH Linux host" abstraction. It is a project-scoped executor that knows how to:

```text
ssh -> host shell -> docker exec -> container shell -> repo command
```

The project does not currently optimize for wide portability across arbitrary Linux layouts. The immediate goal is to make this execution chain reliable in the team's own environment.

## Default Remote Directory Convention

Stage 1 keeps the old "repo vs runtime" separation in principle, but the confirmed current layout is container-first:

```text
host layer:
  SSH endpoint only

container layer:
  repo_dir: /workspace/nnUnet-agent
  run_dir: TBD until experiment-output layout is finalized
```

Rationale:

- `repo_dir` stores the Git checkout, scripts, parsers, schemas, prompts, and tests inside the container.
- `run_dir` is intentionally left open for now because the project has not yet selected datasets, nnU-Net output directories, or the final runtime layout.
- Large nnU-Net artifacts should remain outside Git regardless of whether they live inside the container-mounted workspace or a separate mounted path.

Recommended remote storage split:

```text
Host layer:
  SSH endpoint only

Container layer:
  Repository code:
    /workspace/nnUnet-agent

  Project runtime summaries:
    <TBD runtime directory>

  nnU-Net data and heavy outputs:
    <TBD dataset root>
    <TBD nnUNet_raw path>
    <TBD nnUNet_preprocessed path>
    <TBD nnUNet_results path>
```

## Stage 1 Verification Target

The first verifiable Stage 1 milestone is:

```text
After the repository skeleton is created locally and pushed to GitHub,
the user clones it into the working container.
Then the executor enters the configured container repo_dir and verifies:
1. Python is available
2. the container repo directory exists
3. the executor can run commands inside the container
4. nnU-Net CLI is available once nnU-Net is installed
5. configured dataset path exists once a real dataset is selected
```

This milestone intentionally stops before fingerprint extraction or planning. The goal is to validate the project skeleton plus the host-to-container execution chain with the smallest useful surface area.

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

- `SSHExecutor` is the current production path for Stage 1, but in practice it should evolve into an SSH-plus-container executor rather than a plain remote-shell runner.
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

These operations receive validated inputs and use the executor backend to run deterministic commands inside the container.

## Safety Boundary

Stage 1 must enforce these rules:

```text
1. Agent-facing planning logic does not execute arbitrary shell.
2. High-risk destructive commands require explicit human approval.
3. SSH credentials, hostnames, tokens, and keys are never committed.
4. Medical image data and heavy artifacts are never committed.
5. Every remote execution returns structured stdout, stderr, exit_code, and timing.
6. Host-level Docker access should be configured for non-interactive automation. If docker access still prompts for a password, Stage 1 automation is blocked at the host-to-container boundary.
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
7. container-aware command wrapping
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
