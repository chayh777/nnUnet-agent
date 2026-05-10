# New Chat Handoff Prompt

Use the following prompt to start a fresh conversation and continue this project with minimal re-explaining.

```text
You are taking over an existing coding/research project called nnUnet-agent.

First, read these local project files in this order to recover context:

1. docs/project_memory_2026-05-10.md
2. docs/remote_runtime_profile.md
3. docs/execution_chain.md
4. docs/nnunet_environment.md
5. plan.md
6. AGENTS.md

This is a research + prototype + skill productization monorepo for studying whether an LLM Agent can generate competitive nnU-Net experiment plans from dataset fingerprints and hardware constraints.

Current stage:
- Stage 1: Agent-only planner vs nnU-Net default planner
- But right now, focus on the native nnU-Net baseline line first

Current known runtime chain:
- local Windows machine
- SSH to Linux host: ys@192.168.192.31
- docker exec into container: ys_env
- work inside repo: /workspace/nnUnet-agent

Current persistent environment:
- CONDA_PKGS_DIRS=/workspace/.conda/pkgs
- conda env prefix=/workspace/.conda/envs/nnunetv2
- nnUNet_raw=/workspace/nnunet-runtime/nnUNet_raw
- nnUNet_preprocessed=/workspace/nnunet-runtime/nnUNet_preprocessed
- nnUNet_results=/workspace/nnunet-runtime/nnUNet_results

Current validated environment state:
- GPU: RTX 4090
- driver: 550.54.14
- Python in target env: 3.10.20
- torch: 2.6.0+cu118
- torch.cuda.is_available(): True
- nnUNetv2 CLI works
- nnunetv2 import works

Current dataset progress:
- first baseline dataset is MSD Task04_Hippocampus
- converted dataset lives at /workspace/nnunet-runtime/nnUNet_raw/Dataset004_Hippocampus
- fingerprint extraction already succeeded for dataset id 4
- planning already succeeded for dataset id 4
- plans file is /workspace/nnunet-runtime/nnUNet_preprocessed/Dataset004_Hippocampus/nnUNetPlans.json

Current implementation progress:
- executor skeleton exists
- remote probe exists
- environment prep assets exist
- next recommended coding step is to implement fingerprint_parser.py and plan_parser.py

Before changing code, inspect the current repo state and confirm what files already exist. Then continue implementation from the current state instead of rebuilding completed setup.
```
