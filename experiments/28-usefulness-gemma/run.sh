#!/usr/bin/env bash
# ./run.sh --small    check on the CPU with the small model (no GPU needed)
# ./run.sh            run on the GPU: takes a 1-hour reservation and gives it back whatever happens
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
mkdir -p out
if [[ " $* " == *" --small "* ]]; then
  export CUDA_VISIBLE_DEVICES=""
else
  had_gpu=0
  if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
  "$ROOT/bin/gpu.sh" take 1 >/dev/null
  if [ "$had_gpu" = 0 ]; then
    trap '"$ROOT/bin/gpu.sh" give' EXIT
  fi
fi
"$ROOT/.venv/bin/python" run.py "$@" 2>&1 | tee out/run.log
