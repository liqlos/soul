#!/usr/bin/env bash
# Creates the folder of a new experiment from the skeleton.
#   bin/new-experiment.sh 03 day-length      ->  experiments/03-day-length/
set -euo pipefail
cd "$(dirname "$0")/.."
if [ $# != 2 ]; then echo "usage: $0 NN short-name   (NN: the task number in docs/05-plan.md)" >&2; exit 2; fi
if [[ ! "$1" =~ ^[0-9][0-9]$ ]]; then echo "NN must be two digits, for example 03" >&2; exit 2; fi
if [[ ! "$2" =~ ^[a-z0-9-]+$ ]]; then echo "the name may contain lower-case latin letters, digits and dashes" >&2; exit 2; fi
d="experiments/$1-$2"
if [ -e "$d" ]; then echo "$d already exists" >&2; exit 1; fi
mkdir -p "$d/out"
cp experiments/_skeleton/README.md experiments/_skeleton/run.py experiments/_skeleton/run.sh "$d/"
sed -i "s/__NN__/$1/g" "$d/README.md" "$d/run.py"
chmod +x "$d/run.sh"
echo "$d"
