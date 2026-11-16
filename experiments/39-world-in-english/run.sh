#!/usr/bin/env bash
# ./run.sh --small --stage memory --round smallcheck   a check on the CPU with the small model (no GPU)
# ./run.sh --stage general --round general             the check of the reading, no night (GPU, 1 min)
# ./run.sh --stage memory  --round pilot --seeds 0     one seed of the reading (GPU, 15 min)
# ./run.sh --stage memory  --round seeds3              three seeds of the reading (GPU, 45 min)
# ./run.sh --stage cycle   --round pilot --seeds 0     one seed of the cycle (GPU, 15 min)
# ./run.sh --stage cycle   --round seeds3              three seeds of the cycle (GPU, 45 min)
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false
mkdir -p out
stage=memory; round=pilot; args=()
while [ $# -gt 0 ]; do
  case "$1" in
    --stage) stage="$2"; shift 2;;
    --round) round="$2"; args+=("--round" "$2"); shift 2;;
    *) args+=("$1"); shift;;
  esac
done
if [[ " ${args[*]-} " == *" --small "* ]]; then
  export CUDA_VISIBLE_DEVICES=""
else
  had_gpu=0
  if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
  "$ROOT/bin/gpu.sh" take 2 >/dev/null
  if [ "$had_gpu" = 0 ]; then
    trap '"$ROOT/bin/gpu.sh" give' EXIT
  fi
fi
case "$stage" in
  general) script=memory.py; args+=("--stage" "general");;
  memory) script=memory.py; args+=("--stage" "main");;
  cycle) script=cycle.py;;
  *) echo "unknown stage: $stage" >&2; exit 2;;
esac
"$ROOT/.venv/bin/python" "$script" ${args[@]+"${args[@]}"} 2>&1 | tee "out/run_${stage}_${round}.log"
