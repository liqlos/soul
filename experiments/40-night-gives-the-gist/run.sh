#!/usr/bin/env bash
# ./run.sh --small --stage main --round smallcheck   a check on the CPU with the small model (no GPU, 3 min)
# ./run.sh --stage own  --round own                  the being's own variations (GPU, 13 min)
# ./run.sh --stage main --round pilot --seeds 0      one seed of all seven conditions (GPU, 40 min)
# ./run.sh --stage main --round seeds3 --own-from out/own_pilot.json --hours 3   three seeds (GPU, 80 min)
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
"$ROOT/.venv/bin/python" gist.py ${args[@]+"${args[@]}"} 2>&1 | tee "out/run_${stage}_${round}.log"
