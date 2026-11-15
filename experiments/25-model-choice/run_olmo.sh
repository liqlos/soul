#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"
export HF_HOME="$ROOT/.hf" PYTHONPATH="$ROOT" TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
had_gpu=0
if [ -s "$ROOT/.gpu/reservation.json" ]; then had_gpu=1; fi
"$ROOT/bin/gpu.sh" take 2 >/dev/null
if [ "$had_gpu" = 0 ]; then
  trap '"$ROOT/bin/gpu.sh" give' EXIT
fi
rm -f out/results_olmohybrid.json
"$ROOT/.venv/bin/python" run.py --model olmohybrid > out/run_olmohybrid.log 2>&1
"$ROOT/.venv/bin/python" report.py | tee out/report_olmo.txt
