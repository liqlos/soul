#!/usr/bin/env bash
# ./run_more.sh    the second round of task 25: Gemma-4-12B in 8 bits, Gemma-4-31B and Mistral-Small-3.1-24B-Base in 4 bits (takes the card for three hours and gives it back)
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
mkdir -p out
PY="$ROOT/.venv/bin/python"
had_gpu=0
if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
"$ROOT/bin/gpu.sh" take 3 >/dev/null
if [ "$had_gpu" = 0 ]; then
  trap '"$ROOT/bin/gpu.sh" give' EXIT
fi
rm -f out/results_gemma12_8bit.json out/results_gemma31.json out/results_mistral24.json
"$PY" run.py --model gemma12 --bits 8 --conditions bare > out/run_gemma12_8bit.log 2>&1 || true
while ls "$HF_HOME"/hub/models--google--gemma-4-31B/blobs/*.incomplete >/dev/null 2>&1 || ! ls "$HF_HOME"/hub/models--google--gemma-4-31B/snapshots/*/model.safetensors.index.json >/dev/null 2>&1; do sleep 10; done
"$PY" run.py --model gemma31 > out/run_gemma31.log 2>&1 || true
while ls "$HF_HOME"/hub/models--mistralai--Mistral-Small-3.1-24B-Base-2503/blobs/*.incomplete >/dev/null 2>&1 || ! ls "$HF_HOME"/hub/models--mistralai--Mistral-Small-3.1-24B-Base-2503/snapshots/*/model.safetensors.index.json >/dev/null 2>&1; do sleep 10; done
"$PY" run.py --model mistral24 > out/run_mistral24.log 2>&1 || true
"$PY" report.py | tee out/report_more.txt
