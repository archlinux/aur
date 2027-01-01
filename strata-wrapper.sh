#!/bin/sh
# Strata (gfx803) Launcher Wrapper
# Transparently maps /opt/strata-gfx803/install to a private per-user XDG
# directory via bubblewrap (no chmod 777, no usermod/re-login required).
#
# Optional environment overrides (all CLI args pass straight through to Strata):
#   STRATA_APP_DIR=<path>      Override installation root (default: /opt/strata-gfx803)
#   STRATA_DATA_DIR=<path>     Override per-user data dir (default: $XDG_DATA_HOME/strata-gfx803)
#   STRATA_LAUNCHER=<name>     Force a specific launcher filename inside APP_DIR
#   STRATA_DIRECT=1            Bypass bubblewrap and run directly against APP_DIR/install
#   STRATA_FORCE_BWRAP=1       Always use bubblewrap even if APP_DIR/install is writable
#   STRATA_WRAPPER_DEBUG=1     Print wrapper diagnostics to stderr

set -eu

readonly PROG="strata-gfx803"
readonly APP_DIR="${STRATA_APP_DIR:-/opt/strata-gfx803}"
readonly INSTALL_DIR="${APP_DIR}/install"

# Resolve HOME safely even in minimal desktop/systemd environments
if [ -z "${HOME:-}" ]; then
    HOME=$(getent passwd "$(id -u)" 2>/dev/null | cut -d: -f6 || true)
fi
if [ -z "${HOME:-}" ] || [ ! -d "$HOME" ]; then
    printf '%s: cannot determine a valid HOME directory\n' "$PROG" >&2
    exit 1
fi

readonly DATA_DIR="${STRATA_DATA_DIR:-${XDG_DATA_HOME:-${HOME}/.local/share}/strata-gfx803}"
readonly STATE_DIR="${XDG_STATE_HOME:-${HOME}/.local/state}/strata-gfx803"
readonly USER_INSTALL_DIR="${DATA_DIR}/install"
readonly SEED_STAMP="${DATA_DIR}/.install-seeded"
readonly SEED_LOCK="${DATA_DIR}/.seed.lock"
readonly LOG_FILE="${STATE_DIR}/wrapper.log"

_LOCK_HELD=0
LAUNCHER=""

# ---------------------------------------------------------------------------
# Diagnostics & Cleanup
# ---------------------------------------------------------------------------

debug() {
    [ "${STRATA_WRAPPER_DEBUG:-0}" = "1" ] || return 0
    printf '[%s] %s\n' "$PROG" "$*" >&2
}

cleanup_lock() {
    if [ "$_LOCK_HELD" -eq 1 ]; then
        rm -rf -- "$SEED_LOCK" 2>/dev/null || true
        _LOCK_HELD=0
    fi
}
trap 'cleanup_lock' EXIT INT TERM HUP

die() {
    _msg=$1
    _code=${2:-1}
    cleanup_lock

    printf '%s: error: %s\n' "$PROG" "$_msg" >&2

    if mkdir -p -m 700 -- "$STATE_DIR" 2>/dev/null; then
        _ts=$(date '+%Y-%m-%d %H:%M:%S' 2>/dev/null || printf 'unknown')
        printf '%s [pid=%s] ERROR: %s\n' "$_ts" "$$" "$_msg" >> "$LOG_FILE" 2>/dev/null || true
    fi

    # Surface errors to GUI users launched from .desktop (Terminal=false)
    if [ ! -t 2 ] && command -v notify-send >/dev/null 2>&1; then
        notify-send -u critical -a "Strata" -i "io.github.lgse.Strata" \
            "Strata failed to launch" "$_msg" 2>/dev/null || true
    fi

    exit "$_code"
}

# ---------------------------------------------------------------------------
# Pure POSIX Filesystem Helpers
# ---------------------------------------------------------------------------

real_dir() {
    (CDPATH='' cd -- "$1" 2>/dev/null && pwd -P) || printf '%s\n' "$1"
}

is_dir_empty() {
    _d=$1
    [ -d "$_d" ] || return 0
    set -- "$_d"/* "$_d"/.[!.]* "$_d"/..?*
    for _entry in "$@"; do
        if [ -e "$_entry" ] || [ -L "$_entry" ]; then
            return 1
        fi
    done
    return 0
}

acquire_seed_lock() {
    _tries=0
    while ! mkdir -- "$SEED_LOCK" 2>/dev/null; do
        if [ -f "${SEED_LOCK}/pid" ]; then
            _owner=$(cat "${SEED_LOCK}/pid" 2>/dev/null || true)
            if [ -n "$_owner" ] && ! kill -0 "$_owner" 2>/dev/null; then
                debug "clearing stale seed lock held by dead pid ${_owner}"
                rm -rf -- "$SEED_LOCK" 2>/dev/null || true
                continue
            fi
        fi
        _tries=$((_tries + 1))
        if [ "$_tries" -ge 50 ]; then
            die "timed out waiting for initialization lock (${SEED_LOCK})"
        fi
        sleep 0.1 2>/dev/null || sleep 1
    done
    _LOCK_HELD=1
    printf '%s\n' "$$" > "${SEED_LOCK}/pid" 2>/dev/null || true
}

seed_user_install() {
    mkdir -p -m 700 -- "$DATA_DIR" || die "cannot create data directory: ${DATA_DIR}"
    mkdir -p -- "$USER_INSTALL_DIR" || die "cannot create install directory: ${USER_INSTALL_DIR}"

    [ -f "$SEED_STAMP" ] && return 0

    acquire_seed_lock
    if [ ! -f "$SEED_STAMP" ]; then
        if [ -d "$INSTALL_DIR" ] && ! is_dir_empty "$INSTALL_DIR" && is_dir_empty "$USER_INSTALL_DIR"; then
            debug "seeding ${USER_INSTALL_DIR} from ${INSTALL_DIR}"
            cp -RPp -- "${INSTALL_DIR}/." "${USER_INSTALL_DIR}/" \
                || die "failed to copy initial files into ${USER_INSTALL_DIR}"
            chmod -R u+rwX -- "$USER_INSTALL_DIR" 2>/dev/null || true
        fi
        _ts=$(date '+%Y-%m-%dT%H:%M:%S%z' 2>/dev/null || printf 'seeded')
        printf '%s\n' "$_ts" > "$SEED_STAMP" || die "cannot write seed marker: ${SEED_STAMP}"
    fi
    cleanup_lock
}

resolve_launcher() {
    if [ -n "${STRATA_LAUNCHER:-}" ]; then
        case "$STRATA_LAUNCHER" in
            */*) die "STRATA_LAUNCHER must be a filename inside ${APP_DIR}, not a path" ;;
        esac
        _cand="${APP_DIR}/${STRATA_LAUNCHER}"
        if [ -f "$_cand" ] && [ -x "$_cand" ]; then
            LAUNCHER="$_cand"
            return 0
        fi
        die "requested launcher is missing or not executable: ${_cand}"
    fi

    for _name in start-strata-ui.sh start-strata.sh strata-launcher.sh strata-ui strata; do
        _cand="${APP_DIR}/${_name}"
        if [ -f "$_cand" ] && [ -x "$_cand" ]; then
            LAUNCHER="$_cand"
            return 0
        fi
    done

    die "no executable launcher found in ${APP_DIR}"
}

# ---------------------------------------------------------------------------
# Main Execution Flow
# ---------------------------------------------------------------------------

[ -d "$APP_DIR" ] || die "installation directory not found: ${APP_DIR}"
resolve_launcher

debug "app_dir=${APP_DIR} launcher=${LAUNCHER}"

# Decide between direct execution and per-user bubblewrap bind mount
USE_BWRAP=1
if [ "${STRATA_DIRECT:-0}" = "1" ]; then
    USE_BWRAP=0
elif [ "${STRATA_FORCE_BWRAP:-0}" != "1" ] && [ -d "$INSTALL_DIR" ] && [ -w "$INSTALL_DIR" ]; then
    USE_BWRAP=0
fi

if [ "$USE_BWRAP" -eq 0 ]; then
    if [ ! -d "$INSTALL_DIR" ] || [ ! -w "$INSTALL_DIR" ]; then
        die "STRATA_DIRECT=1 was set, but ${INSTALL_DIR} is not writable by $(id -un)"
    fi
    debug "mode=direct exec=${LAUNCHER}"
    trap - EXIT INT TERM HUP
    exec "$LAUNCHER" "$@"
fi

# Verify mountpoint exists (bwrap cannot mkdir inside read-only /opt)
[ -d "$INSTALL_DIR" ] \
    || die "mountpoint ${INSTALL_DIR} is missing; reinstall the strata-gfx803-bin package"

command -v bwrap >/dev/null 2>&1 \
    || die "bubblewrap (bwrap) is required; install with: sudo pacman -S bubblewrap"

# Prevent self-bind / self-copy if STRATA_DATA_DIR points to APP_DIR
mkdir -p -m 700 -- "$DATA_DIR" || die "cannot create data directory: ${DATA_DIR}"
mkdir -p -- "$USER_INSTALL_DIR" || die "cannot create install directory: ${USER_INSTALL_DIR}"

REAL_SRC=$(real_dir "$USER_INSTALL_DIR")
REAL_DST=$(real_dir "$INSTALL_DIR")
if [ "$REAL_SRC" = "$REAL_DST" ]; then
    die "STRATA_DATA_DIR resolves to ${APP_DIR}; choose a separate user-writable directory"
fi

seed_user_install

# Fast preflight check so namespace restrictions produce an actionable error
_bwrap_err=$(bwrap --dev-bind / / --bind "$REAL_SRC" "$REAL_DST" -- /bin/sh -c : 2>&1) || {
    die "bubblewrap mount namespace failed (${_bwrap_err}). Enable unprivileged user namespaces (kernel.unprivileged_userns_clone=1) or run with STRATA_DIRECT=1."
}

debug "mode=bwrap bind=${REAL_SRC} -> ${REAL_DST}"
trap - EXIT INT TERM HUP
exec bwrap \
    --dev-bind / / \
    --bind "$REAL_SRC" "$REAL_DST" \
    -- "$LAUNCHER" "$@"
