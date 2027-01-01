#!/bin/sh
# System launcher for MayaEngine installed under /usr/lib/maya-engine.
export PYTHONPATH="/usr/lib/maya-engine${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
exec /usr/bin/python3 -m maya_app "$@"
