#!/bin/sh
# Project Maya from the packaged (read-only) source tree, using the system Python.
# Writable state defaults to the system service's folder; MAYA_SH=1 keeps
# maya.py from re-executing maya.sh and creating a virtual environment under /opt.
#
# /etc/project-maya/maya.env is the external configuration for both the systemd
# service and manual /usr/bin/maya invocations.
#
# Running the command as root must not create root-owned files in the service
# state folder: hand off to the dedicated service user when available.
if [ "$(id -u)" -eq 0 ] && id maya >/dev/null 2>&1 && command -v runuser >/dev/null 2>&1; then
    exec runuser -m -u maya -- /usr/bin/maya "$@"
fi

if [ -r /etc/project-maya/maya.env ]; then
    set -a
    # shellcheck disable=SC1091
    . /etc/project-maya/maya.env
    set +a
fi

MAYA_STATE_DIR="${MAYA_STATE_DIR:-/var/lib/project-maya}"
export MAYA_STATE_DIR
# Keep all writable paths (state, calibration/config, caches) together under
# MAYA_STATE_DIR even when the caller did not set HOME/XDG_* manually.
HOME="$MAYA_STATE_DIR"
XDG_CONFIG_HOME="$MAYA_STATE_DIR/.config"
XDG_CACHE_HOME="$MAYA_STATE_DIR/.cache"
export HOME XDG_CONFIG_HOME XDG_CACHE_HOME
export MAYA_SH=1
# Package updates come from pacman; upstream's in-app updater cannot write /opt/project-maya.
export MAYA_UPDATE_CHECK="${MAYA_UPDATE_CHECK:-0}"

# Local-only by default.  Set MAYA_HOST=0.0.0.0 in maya.env only when remote
# access is really intended (and protect it with MAYA_API_KEY / a firewall).
MAYA_HOST="${MAYA_HOST:-127.0.0.1}"

is_true() {
    case "${1:-}" in
        ''|0|false|FALSE|False|no|NO|No|off|OFF|Off) return 1 ;;
        *) return 0 ;;
    esac
}

# Extra raw CLI arguments from maya.env; placed before the dedicated options
# and command-line arguments so explicit values can still override them.
if [ -n "${MAYA_ARGS:-}" ]; then
    set -f
    # shellcheck disable=SC2086
    set -- $MAYA_ARGS "$@"
    set +f
fi

# Repeatable --env KEY=VALUE settings; MAYA_ENV is a whitespace-separated list.
if [ -n "${MAYA_ENV:-}" ]; then
    set -f
    for _kvs in $MAYA_ENV; do
        set -- --env "$_kvs" "$@"
    done
    set +f
fi

# Options from /etc/project-maya/maya.env.  The variable lists are generated
# at package build time from maya.py's argparse definitions
# (/usr/lib/project-maya/maya-cli-options); MAYA_FOO_BAR maps to --foo-bar.
# They are prepended so config-derived options come before MAYA_ARGS and the
# caller's arguments; explicit CLI flags later override the config value.

# shellcheck disable=SC1091
. /usr/lib/project-maya/maya-cli-options

# Value options: non-empty MAYA_FOO_BAR becomes --foo-bar VALUE.
for _var in $MAYA_CLI_VALUE_VARS; do
    eval "_val=\${$_var:-}"
    [ -n "$_val" ] || continue
    _flag=$(printf '%s' "${_var#MAYA_}" | tr '[:upper:]_' '[:lower:]-')
    set -- "--$_flag" "$_val" "$@"
done

# Optional-value options (nargs='?'): truthy passes the bare option; any other
# non-empty value is passed as its argument.
for _var in $MAYA_CLI_OPTIONAL_VARS; do
    eval "_val=\${$_var:-}"
    case "$_val" in
        ''|0|false|FALSE|False|no|NO|No|off|OFF|Off) ;;
        1|true|TRUE|True|yes|YES|on|ON)
            _flag=$(printf '%s' "${_var#MAYA_}" | tr '[:upper:]_' '[:lower:]-')
            set -- "--$_flag" "$@" ;;
        *)
            _flag=$(printf '%s' "${_var#MAYA_}" | tr '[:upper:]_' '[:lower:]-')
            set -- "--$_flag" "$_val" "$@" ;;
    esac
done

# Boolean options: MAYA_FOO_BAR=1/true/yes/on becomes --foo-bar.
for _var in $MAYA_CLI_BOOL_VARS; do
    eval "_val=\${$_var:-}"
    if is_true "$_val"; then
        _flag=$(printf '%s' "${_var#MAYA_}" | tr '[:upper:]_' '[:lower:]-')
        set -- "--$_flag" "$@"
    fi
done

exec python /opt/project-maya/maya.py "$@"
