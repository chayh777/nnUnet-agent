#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="${REPO_ROOT}/configs/nnunet_conda_env.yaml"
ENV_NAME="${NNUNET_CONDA_ENV_NAME:-nnunetv2}"
CONDA_ROOT="${NNUNET_CONDA_ROOT:-/workspace/.conda}"
CONDA_ENVS_DIR="${NNUNET_CONDA_ENVS_DIR:-${CONDA_ROOT}/envs}"
CONDA_PKGS_DIRS="${CONDA_PKGS_DIRS:-${CONDA_ROOT}/pkgs}"
ENV_PREFIX="${NNUNET_CONDA_ENV_PREFIX:-${CONDA_ENVS_DIR}/${ENV_NAME}}"
RUNTIME_ROOT="${NNUNET_RUNTIME_ROOT:-/workspace/nnunet-runtime}"
RAW_DIR="${nnUNet_raw:-${RUNTIME_ROOT}/nnUNet_raw}"
PREPROCESSED_DIR="${nnUNet_preprocessed:-${RUNTIME_ROOT}/nnUNet_preprocessed}"
RESULTS_DIR="${nnUNet_results:-${RUNTIME_ROOT}/nnUNet_results}"

if ! command -v conda >/dev/null 2>&1; then
  echo "conda is required but was not found in PATH" >&2
  exit 1
fi

echo "[prepare] repo_root=${REPO_ROOT}"
echo "[prepare] env_file=${ENV_FILE}"
echo "[prepare] env_name=${ENV_NAME}"
echo "[prepare] env_prefix=${ENV_PREFIX}"
echo "[prepare] conda_pkgs_dirs=${CONDA_PKGS_DIRS}"
echo "[prepare] runtime_root=${RUNTIME_ROOT}"

mkdir -p "${CONDA_ENVS_DIR}" "${CONDA_PKGS_DIRS}"
export CONDA_PKGS_DIRS

if [ ! -d "${ENV_PREFIX}" ]; then
  echo "[prepare] creating conda environment at ${ENV_PREFIX}"
  conda env create -p "${ENV_PREFIX}" -f "${ENV_FILE}"
else
  echo "[prepare] conda environment already exists at ${ENV_PREFIX}"
fi

echo "[prepare] creating runtime directories"
mkdir -p "${RAW_DIR}" "${PREPROCESSED_DIR}" "${RESULTS_DIR}"

echo "[prepare] writing local env helper"
cp "${REPO_ROOT}/scripts/nnunet_env.example.sh" "${REPO_ROOT}/scripts/nnunet_env.sh"

echo "[prepare] done"
echo "Next manual steps:"
echo "  1. source /opt/conda/etc/profile.d/conda.sh"
echo "  2. export CONDA_PKGS_DIRS=${CONDA_PKGS_DIRS}"
echo "  3. conda activate ${ENV_PREFIX}"
echo "  4. source ${REPO_ROOT}/scripts/nnunet_env.sh"
echo "  5. install PyTorch for your CUDA setup"
echo "  6. install nnU-Net manually (editable install if desired)"
echo ""
echo "If the container is recreated later, the environment should still exist at:"
echo "  ${ENV_PREFIX}"
