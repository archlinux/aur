#!/bin/sh
mkdir -p "$HOME/.cache"
export PYTHONPATH="/usr/lib/atorch-dl24p${PYTHONPATH:+:$PYTHONPATH}"
exec python -m load_test_bench.viewer "$@"
