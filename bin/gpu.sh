#!/usr/bin/env bash
# Take or give back the whole GPU for work that runs outside the LocalAI broker (training, loading our own model).
# While we hold the reservation the broker unloads its model and serves nobody: give the GPU back right after the run.
#   bin/gpu.sh take [hours]   reserve for N hours (default 2, at most 6); if we already hold it, extend it
#   bin/gpu.sh give           release our reservation
#   bin/gpu.sh status         who holds the GPU and what uses its memory
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
STATE="$ROOT/.gpu"; FILE="$STATE/reservation.json"; TMP="$STATE/reply.tmp"; mkdir -p "$STATE"
BROKER=http://127.0.0.1:8096
OWNER=soul-lab
rid() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["reservation_id"])' "$FILE"; }
call() { curl -s -m "$1" -o "$TMP" -w '%{http_code}' -X "$2" -H 'Content-Type: application/json' -d "$4" "$BROKER$3" || true; }
case "${1:-status}" in
  take)
    hours="${2:-2}"
    ttl=$(python3 -c 'import sys; h=float(sys.argv[1]); assert h > 0; print(min(21600, max(60, int(round(h * 3600)))))' "$hours")
    if [ -s "$FILE" ]; then
      code=$(call 30 POST "/v1/photo-gpu-reservations/$(rid)/renew" "{\"ttl_seconds\":$ttl}")
      if [ "$code" = 200 ]; then rm -f "$TMP"; rid; exit 0; fi
      if [ "$code" != 404 ] && [ "$code" != 409 ]; then echo "broker did not answer (HTTP $code); reservation kept" >&2; exit 1; fi
      rm -f "$FILE"                                   # our old reservation has expired: take a new one
    fi
    code=$(call 400 POST "/v1/photo-gpu-reservations" "{\"owner\":\"$OWNER\",\"ttl_seconds\":$ttl}")
    if [ "$code" != 200 ]; then echo "GPU is busy (HTTP $code): $(head -c 300 "$TMP" 2>/dev/null)" >&2; rm -f "$TMP"; exit 1; fi
    mv "$TMP" "$FILE"; rid ;;
  give)
    if [ ! -s "$FILE" ]; then echo "no reservation of ours"; exit 0; fi
    code=$(call 120 DELETE "/v1/photo-gpu-reservations/$(rid)" "{\"owner\":\"$OWNER\"}")
    if [ "$code" = 200 ] || [ "$code" = 404 ]; then rm -f "$FILE" "$TMP"; echo "released"
    else echo "could not release (HTTP $code): $(head -c 300 "$TMP" 2>/dev/null)" >&2; exit 1; fi ;;
  status)
    if [ -s "$FILE" ]; then echo "our reservation: $(rid)"; else echo "our reservation: none"; fi
    curl -s -m 5 "$BROKER/v1/status" | python3 -c 'import json,sys; s=json.load(sys.stdin); print("broker: model_state =", s.get("model_state"), "| leases =", len(s.get("leases", [])), "| reservation =", (s.get("admission") or {}).get("photo_gpu_reservation"))' || echo "broker: not reachable"
    nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader ;;
  *) echo "usage: $0 take [hours] | give | status" >&2; exit 2 ;;
esac
