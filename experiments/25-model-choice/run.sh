#!/usr/bin/env bash
# ./run.sh --small    check on the CPU with the small model (no GPU needed)
# ./run.sh            the whole comparison on the GPU: takes a 3-hour reservation once and gives it back at the end
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
mkdir -p out
PY="$ROOT/.venv/bin/python"
if [[ " $* " == *" --small "* ]]; then
  export CUDA_VISIBLE_DEVICES=""
  "$PY" run.py --small --model qwen9base 2>&1 | tee out/run_small.log
  exit 0
fi
had_gpu=0
if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
"$ROOT/bin/gpu.sh" take 3 >/dev/null
if [ "$had_gpu" = 0 ]; then
  trap '"$ROOT/bin/gpu.sh" give' EXIT
fi
rm -f out/results_qwen*.json out/results_gemma*.json out/texts_qwen*.json out/texts_gemma*.json
"$PY" run.py --model qwen27 > out/run_qwen27.log 2>&1 || true
while ls "$HF_HOME"/hub/models--*/blobs/*.incomplete >/dev/null 2>&1; do sleep 10; done
"$PY" run.py --model qwen9base --no-probe > out/run_qwen9base.log 2>&1 &
p1=$!
"$PY" run.py --model gemma12 --no-probe > out/run_gemma12.log 2>&1 &
p2=$!
wait $p1 || true
wait $p2 || true
"$PY" run.py --model qwen9base --probe-only > out/run_qwen9base_probe.log 2>&1 || true
"$PY" run.py --model gemma12 --probe-only > out/run_gemma12_probe.log 2>&1 || true
"$PY" report.py | tee out/report.txt
