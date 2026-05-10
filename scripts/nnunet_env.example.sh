#!/usr/bin/env bash

# Copy this file to scripts/nnunet_env.sh and adjust paths if needed.
# This file is intentionally not committed once customized.

export NNUNET_CONDA_ROOT="${NNUNET_CONDA_ROOT:-/workspace/.conda}"
export CONDA_PKGS_DIRS="${CONDA_PKGS_DIRS:-${NNUNET_CONDA_ROOT}/pkgs}"

export NNUNET_RUNTIME_ROOT="${NNUNET_RUNTIME_ROOT:-/workspace/nnunet-runtime}"
export nnUNet_raw="${nnUNet_raw:-${NNUNET_RUNTIME_ROOT}/nnUNet_raw}"
export nnUNet_preprocessed="${nnUNet_preprocessed:-${NNUNET_RUNTIME_ROOT}/nnUNet_preprocessed}"
export nnUNet_results="${nnUNet_results:-${NNUNET_RUNTIME_ROOT}/nnUNet_results}"

# Optional throughput tuning later, after training starts.
# export nnUNet_n_proc_DA=8
