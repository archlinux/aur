#!/bin/sh
# XMG Control Center (runs as the user; changes go through pkexec + the helper)
exec /usr/bin/python3 /usr/lib/xmg-control-center/app.py "$@"

