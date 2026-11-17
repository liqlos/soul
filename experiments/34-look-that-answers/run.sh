#!/usr/bin/env bash
# ./run.sh --small --part both --round smallcheck          CPU, the small model
# ./run.sh --part a --round a_pilot --seeds 0              GPU, part A, one seed
# ./run.sh --part b --round b_pilot --seeds 0 --hours 2    GPU, part B, one seed
# ./run.sh --part a --round a_seeds3 --hours 1
# ./run.sh --part b --round b_seeds3 --hours 3
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false
mkdir -p out
part=b; round=pilot; hours=2; args=()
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
"$ROOT/.venv/bin/python" look.py ${args[@]+"${args[@]}"} 2>&1 | tee "out/run_${part}_${round}.log"
