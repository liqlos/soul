#!/usr/bin/env bash
# ./run.sh --small    the check that the chunked loss equals the shared one, on the CPU
# ./run.sh            the whole grid on the GPU (context curve, training pieces, a day); takes a 3-hour reservation and gives it back
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
mkdir -p out
if [[ " $* " == *" --small "* ]]; then
  export CUDA_VISIBLE_DEVICES=""
else
  had_gpu=0
  if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
  "$ROOT/bin/gpu.sh" take 3 >/dev/null
  if [ "$had_gpu" = 0 ]; then
    trap '"$ROOT/bin/gpu.sh" give' EXIT
  fi
fi
"$ROOT/.venv/bin/python" run.py "$@" 2>&1 | tee out/run.log
