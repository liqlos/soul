#!/usr/bin/env bash
# ./run.sh --small --round smallcheck            CPU (needs a small model with a picture processor)
# ./run.sh --part step0 --round step0 --hours 1  GPU, step 0 only: one picture, one text
# ./run.sh --part both --round seeds3 --hours 1  GPU, part A on three seeds, then part B if A passed
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false
mkdir -p out
part=a; round=pilot; hours=1; args=()
while [ $# -gt 0 ]; do
  case "$1" in
    --part) part="$2"; args+=("--part" "$2"); shift 2;;
    --round) round="$2"; args+=("--round" "$2"); shift 2;;
    --hours) hours="$2"; shift 2;;
    *) args+=("$1"); shift;;
  esac
done
if [[ " ${args[*]-} " == *" --small "* ]]; then
  export CUDA_VISIBLE_DEVICES=""
else
  had_gpu=0
  if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
  "$ROOT/bin/gpu.sh" take "$hours" >/dev/null
  if [ "$had_gpu" = 0 ]; then
    trap '"$ROOT/bin/gpu.sh" give' EXIT
  fi
fi
"$ROOT/.venv/bin/python" run.py ${args[@]+"${args[@]}"} 2>&1 | tee "out/run_${part}_${round}.log"
