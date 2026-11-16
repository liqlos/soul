#!/usr/bin/env bash
# ./run.sh --small [--round NAME]   check on the CPU with the small model (no GPU needed)
# ./run.sh [--round NAME]           run on the GPU: takes a reservation and releases it whatever happens
# Every round writes its own files: out/results_<round>.json and out/run_<round>.log; an existing file is never written over.
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false
ROUND="pilot"; args=("$@"); i=0
while [ "$i" -lt "${#args[@]}" ]; do
  if [ "${args[$i]}" = "--round" ]; then i=$((i+1)); ROUND="${args[$i]}"; fi
  i=$((i+1))
done
mkdir -p out
if [ -e "out/run_$ROUND.log" ]; then
  echo "out/run_$ROUND.log exists: every round writes its own file" >&2; exit 1
fi
if [[ " $* " == *" --small "* ]]; then
  export CUDA_VISIBLE_DEVICES=""
else
  had_gpu=0
  if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
  "$ROOT/bin/gpu.sh" take 2 >/dev/null
  if [ "$had_gpu" = 0 ]; then
    trap '"$ROOT/bin/gpu.sh" give' EXIT
  fi
fi
"$ROOT/.venv/bin/python" run.py "$@" 2>&1 | tee "out/run_$ROUND.log"
