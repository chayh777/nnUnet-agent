#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="${REPO_ROOT}/configs/nnunet_conda_env.yaml"
ENV_NAME="${NNUNET_CONDA_ENV_NAME:-nnunetv2}"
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
echo "[prepare] runtime_root=${RUNTIME_ROOT}"

if ! conda env list | awk '{print $1}' | grep -Fxq "${ENV_NAME}"; then
  echo "[prepare] creating conda environment ${ENV_NAME}"
  conda env create -f "${ENV_FILE}"
else
  echo "[prepare] conda environment ${ENV_NAME} already exists"
fi

echo "[prepare] creating runtime directories"
mkdir -p "${RAW_DIR}" "${PREPROCESSED_DIR}" "${RESULTS_DIR}"

echo "[prepare] writing local env helper"
cp "${REPO_ROOT}/scripts/nnunet_env.example.sh" "${REPO_ROOT}/scripts/nnunet_env.sh"

echo "[prepare] done"
echo "Next manual steps:"
echo "  1. source /opt/conda/etc/profile.d/conda.sh"
echo "  2. conda activate ${ENV_NAME}"
echo "  3. source ${REPO_ROOT}/scripts/nnunet_env.sh"
echo "  4. install PyTorch for your CUDA setup"
echo "  5. install nnU-Net manually (editable install if desired)"

