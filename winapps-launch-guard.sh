#!/usr/bin/env bash
# Launch guard for WinApps (added by the winapps-git package; not part of upstream).
#
# Why: every app launch opens its own RDP connection to the one Windows
# session. If a second connection arrives while the first is still logging in
# (for example clicking a launcher again during a cold start of the VM),
# Windows drops the first one mid-logon and the session is left without its
# RemoteApp shell. No window then appears for that launch or any later one
# until Windows is restarted.
#
# What: launches take turns through the "boot Windows, connect, log in" phase.
# A launch holds a lock until its FreeRDP has been running for SETTLE_SECONDS
# (or it exits). A launch that arrives in the meantime waits, then proceeds.
# Everything else is passed straight through to the upstream script.

REAL="/usr/share/winapps/bin/winapps"
SETTLE_SECONDS="${WINAPPS_GUARD_SETTLE_SECONDS:-15}"
MAX_WAIT_SECONDS=240
LOCK="${XDG_RUNTIME_DIR:-/tmp}/winapps-launch.lock"

# Commands that open no RDP connection need no guard.
case "${1:-}" in
    "" | help | killrdp | cleanrdp) exec "$REAL" "$@" ;;
esac

# Without flock or a usable lock file, behave exactly like upstream.
if ! command -v flock &>/dev/null || ! { exec 9>"$LOCK"; } 2>/dev/null; then
    exec "$REAL" "$@"
fi

if ! flock -n 9; then
    notify-send --expire-time=6000 --icon="dialog-information" --app-name="WinApps" \
        "WinApps" "Another Windows app is still starting.\nThis one will open as soon as it is ready." &>/dev/null
    # If the wait times out, carry on anyway rather than never launching.
    flock -w "$MAX_WAIT_SECONDS" 9 || true
fi

"$REAL" "$@" 9>&- <&0 &
CHILD=$!

# Keep the lock until this launch's FreeRDP has been up long enough to finish
# logging in, or until the launch ends.
UP=0
while kill -0 "$CHILD" 2>/dev/null && ((UP < SETTLE_SECONDS)); do
    sleep 1
    if pgrep -P "$CHILD" -f freerdp &>/dev/null; then
        UP=$((UP + 1))
    fi
done
exec 9>&-

wait "$CHILD"
exit $?
