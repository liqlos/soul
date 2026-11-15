#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
had_gpu=0
if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
"$ROOT/bin/gpu.sh" take 3 >/dev/null
if [ "$had_gpu" = 0 ]; then
  trap '"$ROOT/bin/gpu.sh" give' EXIT
fi
"$ROOT/.venv/bin/python" recon.py "${1:-olmohybrid,lfm24,gemma26,nemotron35}" > out/recon.log 2>&1
