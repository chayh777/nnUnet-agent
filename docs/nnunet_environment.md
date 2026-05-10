# nnU-Net Environment Preparation

## Goal

Prepare the container environment so `nnU-Net` can be installed manually afterwards with the least friction.

This repository currently targets the team's confirmed runtime chain:

```text
Windows control machine
-> SSH to Linux host
-> docker exec into ys_env
-> work inside /workspace/nnUnet-agent
```

## Confirmed Current Runtime

Confirmed environment facts:

- SSH host: `192.168.192.31`
- SSH user: `ys`
- Container name: `ys_env`
- Container repository directory: `/workspace/nnUnet-agent`
- Conda binary: `/opt/conda/bin/conda`
- Current base Python: `3.8.12`
- Container is recreated with a bind mount at `/data2/ys -> /workspace`

## Why A New Conda Environment Is Needed

The current container base Python is too old for current `nnU-Net v2` setup guidance.

According to the official `nnU-Net` installation guide, first-time setup should:

- use Python `3.10` or newer
- install PyTorch for the target hardware first
- install `nnunetv2` only after PyTorch is in place
- define `nnUNet_raw`, `nnUNet_preprocessed`, and `nnUNet_results`

Source:
- [nnU-Net README](https://github.com/MIC-DKFZ/nnUNet)
- [nnU-Net Installation and Setup](https://github.com/MIC-DKFZ/nnUNet/blob/master/documentation/getting-started/installation-and-setup.md)

## What This Repository Prepares

This repository now provides:

- `configs/nnunet_conda_env.yaml`
  A minimal Conda environment template with Python `3.10`, `pip`, `setuptools`, `wheel`, and `git`
- `scripts/nnunet_env.example.sh`
  A shell template for `nnUNet_raw`, `nnUNet_preprocessed`, and `nnUNet_results`
- `scripts/prepare_nnunet_env.sh`
  A preparation script that creates the Conda environment, creates runtime directories, and materializes a local `scripts/nnunet_env.sh`

This preparation intentionally does **not** install:

- PyTorch
- `nnunetv2`
- optional extras such as `hiddenlayer`

Those final install steps remain manual by design.

## Persistent Conda Convention

Because the container is recreated while `/workspace` is bind-mounted from the host, the Conda environment and package cache must also live under `/workspace` if you want them to survive container recreation.

The repository now assumes this default persistent layout:

```text
/workspace/.conda/pkgs
/workspace/.conda/envs/nnunetv2
```

This avoids:

- losing the environment when the container is recreated
- `NoWritablePkgsDirError` caused by trying to write into `/opt/conda/pkgs`

## Default Runtime Path Convention

Until a real dataset root is chosen, the default runtime root is:

```text
/workspace/nnunet-runtime
```

Which expands to:

```text
/workspace/nnunet-runtime/nnUNet_raw
/workspace/nnunet-runtime/nnUNet_preprocessed
/workspace/nnunet-runtime/nnUNet_results
```

These defaults can be changed later by editing `scripts/nnunet_env.sh` or exporting variables before sourcing it.

## Recommended Manual Install Sequence

After the preparation step succeeds inside the container:

```bash
source /opt/conda/etc/profile.d/conda.sh
export CONDA_PKGS_DIRS=/workspace/.conda/pkgs
conda activate /workspace/.conda/envs/nnunetv2
source /workspace/nnUnet-agent/scripts/nnunet_env.sh
```

Then install PyTorch for the actual CUDA/GPU situation first, and only afterwards install `nnU-Net`.

For editable installation, the official `nnU-Net` guidance is to run `pip install -e .` from a local checkout of the `nnUNet` repository after PyTorch is already installed.

## What Is Still Intentionally Deferred

These items remain unresolved on purpose:

- the real dataset root
- the final storage location for large training artifacts
- the exact PyTorch build to install
- the final editable checkout location for upstream `nnUNet`
- whether the project will vendor specific `nnU-Net` wrappers later

## Next Validation Step

## One-Time Preparation Command

Inside the container, the recommended one-time preparation command is:

```bash
cd /workspace/nnUnet-agent
bash scripts/prepare_nnunet_env.sh
```

## Practical Manual Install Flow

Inside the container:

```bash
cd /workspace/nnUnet-agent
source /opt/conda/etc/profile.d/conda.sh
export CONDA_PKGS_DIRS=/workspace/.conda/pkgs
conda activate /workspace/.conda/envs/nnunetv2
source scripts/nnunet_env.sh
```

Then:

1. install PyTorch manually for the actual CUDA/GPU setup
2. verify `torch.cuda.is_available()`
3. install `nnU-Net` manually
4. verify `nnUNetv2_plan_experiment` is on PATH

For editable install, the intended final step is still:

```bash
pip install -e .
```

run from your chosen local checkout of the upstream `nnUNet` repository after PyTorch is installed.

## Next Validation Step

Once the environment is prepared and you manually install PyTorch plus `nnU-Net`, the next verification should be:

```bash
source /opt/conda/etc/profile.d/conda.sh
export CONDA_PKGS_DIRS=/workspace/.conda/pkgs
conda activate /workspace/.conda/envs/nnunetv2
source /workspace/nnUnet-agent/scripts/nnunet_env.sh
python --version
command -v nnUNetv2_plan_experiment
echo "$nnUNet_raw"
echo "$nnUNet_preprocessed"
echo "$nnUNet_results"
```
