#!/usr/bin/env bash
# ./run.sh --small --stage score --round smallcheck          CPU, the rescoring of the continuations (small model)
# ./run.sh --small --stage main  --round smallcheck          CPU, the seven conditions (small model)
# ./run.sh --stage score --round score                       GPU, the two candidates on the 240 continuations
# ./run.sh --stage main  --round seed0 --seeds 0             GPU, one seed of all seven conditions
# ./run.sh --stage main  --round seed1 --seeds 1 --own-from out/own_rescored_score.json
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false
mkdir -p out
stage=main; round=pilot; hours=2; args=()
while [ $# -gt 0 ]; do
  case "$1" in
    --stage) stage="$2"; args+=("--stage" "$2"); shift 2;;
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
"$ROOT/.venv/bin/python" equal.py ${args[@]+"${args[@]}"} 2>&1 | tee "out/run_${stage}_${round}.log"
