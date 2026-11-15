#!/usr/bin/env bash
# Checks the shared library (soul/) on the CPU with the small model. Needs no GPU. Takes a few minutes.
#   bin/test.sh          on the CPU
#   bin/test.sh --gpu    on the GPU with the default model (Gemma-4-12B, 4 bits) (take the GPU first: bin/gpu.sh take)
set -euo pipefail
cd "$(dirname "$0")/.."
export HF_HOME="$PWD/.hf" PYTHONPATH="$PWD" TOKENIZERS_PARALLELISM=false
if [ "${1:-}" = "--gpu" ]; then
  export SOUL_TEST_MODEL="google/gemma-4-12B" SOUL_TEST_TOL=0.3
  exec .venv/bin/python tests/test_soul.py
else
  export CUDA_VISIBLE_DEVICES=""
  exec .venv/bin/python tests/test_soul.py 2> >(grep -v -E 'falling back to its reference|Loading weights' >&2)
fi
