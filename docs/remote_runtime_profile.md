# Remote Runtime Profile

## Purpose

This document records the currently confirmed remote execution environment for this project so future sessions can continue without rediscovering the same operational details.

## Current Connection Chain

The project does **not** run directly on the local Windows machine.

The confirmed execution path is:

```text
Windows workstation
-> SSH to Linux host
-> docker exec into working container
-> run project commands inside the container checkout
```

## Confirmed SSH Endpoint

- SSH host: `192.168.192.31`
- SSH user: `ys`
- Login style: key-based SSH is enabled

Example host connection:

```bash
ssh ys@192.168.192.31
```

## Confirmed Container Runtime

- Container runtime: `docker`
- Container name: `ys_env`
- Container entry shell: `/bin/bash`

Example container entry:

```bash
docker exec -it ys_env /bin/bash
```

Example non-interactive execution:

```bash
ssh ys@192.168.192.31 "docker exec -i ys_env /bin/bash -lc 'cd /workspace/nnUnet-agent && python --version'"
```

## Confirmed Repository Location

Inside the container:

```text
/workspace/nnUnet-agent
```

The container is started with a bind mount:

```text
/data2/ys -> /workspace
```

This means anything stored under `/workspace` persists across container recreation.

## Container Recreation Caveat

The container itself may be recreated with `docker run`, so anything stored **outside** `/workspace` is not reliable for persistence.

This is why project-persistent assets should live under:

```text
/workspace/.conda
/workspace/nnunet-runtime
/workspace/nnUnet-agent
```

## Confirmed Persistent Conda Layout

The project now assumes:

```text
CONDA_PKGS_DIRS=/workspace/.conda/pkgs
conda env prefix=/workspace/.conda/envs/nnunetv2
```

This avoids:

- losing the environment when the container is recreated
- permission issues writing to `/opt/conda/pkgs`

## Confirmed nnU-Net Runtime Layout

Until a real dataset root is selected, the default runtime directories are:

```text
/workspace/nnunet-runtime/nnUNet_raw
/workspace/nnunet-runtime/nnUNet_preprocessed
/workspace/nnunet-runtime/nnUNet_results
```

These are exported by:

```text
/workspace/nnUnet-agent/scripts/nnunet_env.sh
```

## Verified Environment Facts

Confirmed during setup:

- Container Python base: `Python 3.8.12`
- Prepared Conda env target: `/workspace/.conda/envs/nnunetv2`
- Prepared Conda env Python: `Python 3.10.20`
- GPU model visible from container: `NVIDIA GeForce RTX 4090`
- Driver version visible from container: `550.54.14`

## Current Known Constraints

- `nnU-Net` is **not** installed by the project automatically.
- PyTorch should be installed manually in the prepared `nnunetv2` Conda environment.
- `nnU-Net` itself should then be installed manually, ideally with editable install if local source modification is desired.
- No real dataset root has been chosen yet.

## Recommended Session Bootstrap

When resuming work in a new session, the minimum environment bootstrap inside the container is:

```bash
cd /workspace/nnUnet-agent
source /opt/conda/etc/profile.d/conda.sh
export CONDA_PKGS_DIRS=/workspace/.conda/pkgs
conda activate /workspace/.conda/envs/nnunetv2
source scripts/nnunet_env.sh
```

## Recommended Quick Health Checks

```bash
python --version
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.version.cuda)"
command -v nnUNetv2_plan_experiment
echo "$nnUNet_raw"
echo "$nnUNet_preprocessed"
echo "$nnUNet_results"
```
