# Project Memory

Date: `2026-05-10`

## Project Identity

Project name:

```text
nnUnet-agent
```

Project goal:

```text
Study whether an LLM Agent can learn nnU-Net planning heuristics from dataset fingerprints and hardware constraints, then generate competitive experiment plans compared with the native nnU-Net default planner.
```

This is a:

```text
research + prototype + skill productization monorepo
```

It is **not** a pure Skill repository.

## Master Plan Source

The high-level project plan lives in:

- [plan.md](D:/Study/大创/repo/nnU-net/plan.md)

Core phase structure from that file:

1. `Agent-only planner vs nnU-Net default planner`
2. multi-dataset stratified analysis
3. final Skill-shape decision
4. Agent audit experiments
5. pure nnU-Net vs parallel nnU-Net

## Current Stage

Current stage:

```text
Stage 1: Agent-only planner vs nnU-Net default planner
```

But the project is currently focused on the **native nnU-Net baseline line first**, before building the Agent line.

More precise status:

```text
Stage 1-A: environment and execution bootstrap -> complete
Stage 1-B: native nnU-Net baseline dry run -> first dataset planning complete
```

## What Has Been Completed

### Repository and Planning

Completed:

- initial monorepo skeleton
- execution-chain documentation
- remote runtime profile documentation
- nnU-Net environment preparation documentation
- Stage 1 bootstrap plan document
- AGENTS.md repository guidance

Important files:

- [AGENTS.md](D:/Study/大创/repo/nnU-net/AGENTS.md)
- [README.md](D:/Study/大创/repo/nnU-net/README.md)
- [PROJECT_PLAN.md](D:/Study/大创/repo/nnU-net/PROJECT_PLAN.md)
- [docs/execution_chain.md](D:/Study/大创/repo/nnU-net/docs/execution_chain.md)
- [docs/remote_runtime_profile.md](D:/Study/大创/repo/nnU-net/docs/remote_runtime_profile.md)
- [docs/nnunet_environment.md](D:/Study/大创/repo/nnU-net/docs/nnunet_environment.md)
- [docs/superpowers/plans/2026-05-09-stage1-bootstrap-modeb.md](D:/Study/大创/repo/nnU-net/docs/superpowers/plans/2026-05-09-stage1-bootstrap-modeb.md)

### Code Infrastructure

Completed baseline code:

- [src/nnunet_agent_planner/execution/base.py](D:/Study/大创/repo/nnU-net/src/nnunet_agent_planner/execution/base.py)
- [src/nnunet_agent_planner/execution/result.py](D:/Study/大创/repo/nnU-net/src/nnunet_agent_planner/execution/result.py)
- [src/nnunet_agent_planner/execution/ssh_executor.py](D:/Study/大创/repo/nnU-net/src/nnunet_agent_planner/execution/ssh_executor.py)
- [src/nnunet_agent_planner/execution/local_executor.py](D:/Study/大创/repo/nnU-net/src/nnunet_agent_planner/execution/local_executor.py)
- [src/nnunet_agent_planner/experiments/remote_probe.py](D:/Study/大创/repo/nnU-net/src/nnunet_agent_planner/experiments/remote_probe.py)
- [scripts/verify_remote_env.py](D:/Study/大创/repo/nnU-net/scripts/verify_remote_env.py)

Completed environment-preparation assets:

- [configs/nnunet_conda_env.yaml](D:/Study/大创/repo/nnU-net/configs/nnunet_conda_env.yaml)
- [scripts/nnunet_env.example.sh](D:/Study/大创/repo/nnU-net/scripts/nnunet_env.example.sh)
- [scripts/prepare_nnunet_env.sh](D:/Study/大创/repo/nnU-net/scripts/prepare_nnunet_env.sh)

### Testing

The Stage 1 local skeleton verification passed with focused unit tests.

Key test files:

- [tests/unit/test_repo_baseline.py](D:/Study/大创/repo/nnU-net/tests/unit/test_repo_baseline.py)
- [tests/unit/test_config_examples_exist.py](D:/Study/大创/repo/nnU-net/tests/unit/test_config_examples_exist.py)
- [tests/unit/test_execution_result.py](D:/Study/大创/repo/nnU-net/tests/unit/test_execution_result.py)
- [tests/unit/test_executor_contract.py](D:/Study/大创/repo/nnU-net/tests/unit/test_executor_contract.py)
- [tests/unit/test_remote_probe.py](D:/Study/大创/repo/nnU-net/tests/unit/test_remote_probe.py)
- [tests/unit/test_ssh_executor.py](D:/Study/大创/repo/nnU-net/tests/unit/test_ssh_executor.py)
- [tests/unit/test_verify_remote_env_script.py](D:/Study/大创/repo/nnU-net/tests/unit/test_verify_remote_env_script.py)

### Git / Remote Repository

Remote repository:

- [GitHub origin](https://github.com/chayh777/nnUnet-agent)

Confirmed branch:

```text
master
```

## Confirmed Runtime and Server Topology

This project does **not** currently run directly on the local Windows machine.

Confirmed execution chain:

```text
Windows workstation
-> SSH to Linux host
-> docker exec into container
-> work inside container checkout
```

Confirmed SSH endpoint:

```text
host: 192.168.192.31
user: ys
```

Confirmed container:

```text
container_name: ys_env
container_shell: /bin/bash
container_repo_dir: /workspace/nnUnet-agent
```

Confirmed persistence rule:

```text
/data2/ys is bind-mounted to /workspace
```

Therefore anything that must survive container recreation should live under `/workspace`.

## Confirmed Persistent Paths

Persistent Conda layout:

```text
CONDA_PKGS_DIRS=/workspace/.conda/pkgs
conda env prefix=/workspace/.conda/envs/nnunetv2
```

Persistent nnU-Net runtime layout:

```text
/workspace/nnunet-runtime/nnUNet_raw
/workspace/nnunet-runtime/nnUNet_preprocessed
/workspace/nnunet-runtime/nnUNet_results
```

Helper environment file:

```text
/workspace/nnUnet-agent/scripts/nnunet_env.sh
```

## Confirmed Environment State

Confirmed by direct verification:

- GPU visible in container: `NVIDIA GeForce RTX 4090`
- Driver: `550.54.14`
- Conda env path: `/workspace/.conda/envs/nnunetv2`
- Conda env Python: `3.10.20`
- PyTorch:
  - version: `2.6.0+cu118`
  - `torch.cuda.is_available() == True`
  - `torch.version.cuda == 11.8`
- `nnUNetv2_plan_experiment` is on PATH
- `import nnunetv2` works

## Dataset Work Completed

Selected first baseline dataset:

```text
MSD Task04_Hippocampus
```

Reasoning:

- classic medical segmentation benchmark
- strongly associated with nnU-Net style evaluations
- small enough for first clean baseline on a 4090
- still meaningful for later planning comparison

Confirmed data state:

- MSD dataset converted successfully with `nnUNetv2_convert_MSD_dataset`
- resulting raw dataset:

```text
/workspace/nnunet-runtime/nnUNet_raw/Dataset004_Hippocampus
```

Verified structure:

- `dataset.json`
- `imagesTr`
- `imagesTs`
- `labelsTr`

## Native nnU-Net Baseline Progress

Completed:

1. `nnUNetv2_convert_MSD_dataset -i /workspace/nnunet-data/msd/Task04_Hippocampus`
2. `nnUNetv2_extract_fingerprint -d 4`
3. `nnUNetv2_plan_experiment -d 4`

Fingerprint extraction completed successfully.

Planning completed successfully.

Important planning output:

```text
/workspace/nnunet-runtime/nnUNet_preprocessed/Dataset004_Hippocampus/nnUNetPlans.json
```

Notable planning observations from the successful run:

- `3d_lowres` was dropped
- both `2d` and `3d_fullres` configurations were proposed
- `3d_fullres` patch size: `(40, 56, 40)`
- `3d_fullres` batch size: `9`
- `3d_fullres` spacing: `[1., 1., 1.]`
- `2d` patch size: `(56, 40)`
- `2d` batch size: `366`

## What Is Not Done Yet

Not started or not completed yet:

- parser for dataset fingerprint
- parser for `nnUNetPlans.json`
- structured plan-summary generation
- Agent candidate plan schema implementation
- plan comparator
- hard checker
- actual Agent planner generation
- training / smoke training on Dataset004_Hippocampus
- selection of a real persistent dataset root beyond the first experimental drop

## Recommended Immediate Next Step

The next best implementation step is:

```text
implement fingerprint_parser.py and plan_parser.py
```

Reason:

- there is now a real fingerprint output and a real `nnUNetPlans.json`
- the project should move from environment setup to structure extraction
- this creates the bridge to later Agent planning and comparison

## Suggested Near-Term Roadmap

1. parse fingerprint output
2. parse `nnUNetPlans.json`
3. produce structured summaries
4. define Agent plan schema
5. implement default-plan vs agent-plan comparator
6. implement hard checker
7. only then start the first Agent candidate planning loop

## Session Bootstrap Commands

When resuming work inside the container:

```bash
cd /workspace/nnUnet-agent
source /opt/conda/etc/profile.d/conda.sh
export CONDA_PKGS_DIRS=/workspace/.conda/pkgs
conda activate /workspace/.conda/envs/nnunetv2
source scripts/nnunet_env.sh
```

Useful validation commands:

```bash
python --version
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.version.cuda)"
python -c "import nnunetv2; print('nnunetv2 import ok')"
command -v nnUNetv2_plan_experiment
echo "$nnUNet_raw"
echo "$nnUNet_preprocessed"
echo "$nnUNet_results"
```
