#!/bin/sh
export PYTHONPATH="/usr/lib/maya-engine${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
exec /usr/bin/python3 -c 'import sys; from maya_app.launch import gui_main; raise SystemExit(gui_main(sys.argv[1:]))' "$@"
