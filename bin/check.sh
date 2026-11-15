#!/usr/bin/env bash
# One look at the state of the project and of the machine. Run it at the start and at the end of every session.
set -uo pipefail
cd "$(dirname "$0")/.."
W=0
warn() { echo "WARNING: $*"; W=1; }
echo "Project: $PWD"
if [ "$(git config core.hooksPath || true)" != ".githooks" ]; then warn "commit check is off; turn it on: git config core.hooksPath .githooks"; fi
n=$(git status --short | wc -l)
if [ "$n" = 0 ]; then echo "Git: clean; last commit: $(git log --oneline | head -1)"; else warn "uncommitted changes: $n (see git status)"; fi
free=$(df -BG --output=avail . | tail -1 | tr -dc 0-9)
echo "Disk: $free GB free"
if [ "$free" -lt 25 ]; then warn "less than 25 GB free: delete large weights and raw data of past experiments"; fi
if .venv/bin/python -c 'import torch, transformers, peft' 2>/dev/null; then echo "Environment: OK"; else warn "the .venv environment does not work"; fi
echo "GPU:"; bin/gpu.sh status | sed 's/^/  /'
if [ -s .gpu/reservation.json ]; then warn "the GPU reservation is ours; if the run is over, release it: bin/gpu.sh give"; fi
s=$(tmux ls 2>/dev/null | grep '^soul' | cut -d: -f1 | tr '\n' ' ')
if [ -n "$s" ]; then warn "project tmux sessions are running: $s"; fi
echo "Plan (docs/05-plan.md):"
total=$(grep -c -E '^[0-9]+\. \*\*' docs/05-plan.md)
echo "  tasks in total: $total"
grep -o -E '^ +Status: (not started|in progress|done|failed)' docs/05-plan.md | sed 's/^ *//' | sort | uniq -c | sed 's/^ */  /'
echo "  tasks without a Status line are not started"
echo "Proposals in docs/10-proposals.md: $(grep -c -E '^### ' docs/10-proposals.md)"
if [ "$W" = 0 ]; then echo "All good."; fi
