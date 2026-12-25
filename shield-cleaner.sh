#!/bin/bash

#═══════════════════════════════════════════════════════════════════════════════
#  ███████╗██╗  ██╗██╗███████╗██╗     ██╗  ██╗   System Cleaner v2.0
#  ██╔════╝██║  ██║██║██╔════╝██║     ██║  ██║   Advanced Maintenance Tool
#  ███████╗███████║██║█████╗  ██║     ██║  ██║   For Arch Linux Systems
#  ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║
#  ███████║██║  ██║██║███████╗███████╗██████╔╝   Licensed under MIT
#  ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝
#═══════════════════════════════════════════════════════════════════════════════
#
# SHIELD-Intelligence Cleaner v2.0 — safety-first rewrite.
# by SHIELD Intelligence — https://shieldintelligence.in
#
# Design rules (do not regress):
#   * --dry-run never modifies anything and never invokes sudo.
#   * No shell-string execution anywhere: external commands are always run
#     as quoted argv arrays ("$cmd" args...), never through a string.
#   * No blanket deletion of ~/.cache, /tmp or /var/tmp. Directory contents
#     are removed only from explicit, validated, per-module cache dirs.
#   * Browser cleanup uses a fixed allowlist of disposable cache directory
#     names only; profiles, IndexedDB, Service Workers, File System storage
#     and site data are never touched.
#   * Running applications are detected and their caches skipped, never killed.
#   * Freed space is measured before/after and clamped at zero.
#
# Exit status: 0 = all selected operations succeeded/skipped cleanly,
#              1 = at least one operation failed,
#              2 = usage error,
#              130 = interrupted.

set -o pipefail

readonly APP_NAME="SHIELD-Intelligence Cleaner"
readonly APP_ORG="SHIELD Intelligence"
readonly APP_WEBSITE="https://shieldintelligence.in"
readonly APP_VERSION="2.0.0"
readonly APP_LICENSE="MIT"

# Runtime configuration
DRY_RUN=false
AUTO_YES=false
VERBOSE=false
QUIET=false
INTERACTIVE_MODE=false
RAM_DEPRECATED=false
JOURNAL_SIZE=""
readonly DEFAULT_JOURNAL_SIZE="200M"
readonly PACCACHE_KEEP=3

# Pacman lock file (env override exists for isolated fixture tests only;
# a relative override is ignored and the real path is used).
PACMAN_DB_LCK="${SHIELD_CLEANER_PACMAN_DB_LCK:-/var/lib/pacman/db.lck}"
if [[ "$PACMAN_DB_LCK" != /* ]]; then
    PACMAN_DB_LCK="/var/lib/pacman/db.lck"
fi
readonly PACMAN_DB_LCK

# Mountinfo source for mountpoint detection (env override exists for
# isolated failure fixtures only; a relative override is ignored).
MOUNTINFO_PATH="${SHIELD_CLEANER_MOUNTINFO:-/proc/self/mountinfo}"
if [[ "$MOUNTINFO_PATH" != /* ]]; then
    MOUNTINFO_PATH="/proc/self/mountinfo"
fi
readonly MOUNTINFO_PATH
declare -a MOUNT_POINTS=()

# Module registry (canonical execution order). Parallel arrays indexed alike.
readonly -a MODULE_KEYS=(pacman yay journal thumbnails temp trash npm pnpm bun gradle discord browser-cache flatpak snap)
# NOTE: module functions are dispatched by an explicit case statement in
# the execution loop below (not via a function-name array), so every call
# is directly visible to static analysis (ShellCheck SC2329).
readonly -a MODULE_LABELS=("Pacman cache" "Yay cache" "System journal" "Thumbnail cache" "Temporary files" "Trash" "npm cache" "pnpm store" "Bun cache" "Gradle caches" "Discord cache" "Browser cache" "Flatpak unused" "Snap disabled revisions")
readonly -a MODULE_PROMPTS=(
    "Clean pacman package cache (keeps the 3 newest versions of each package)?"
    "Remove downloaded AUR build trees under ~/.cache/yay (next build re-downloads/re-clones)?"
    "Vacuum systemd journal logs?"
    "Clear the thumbnail cache?"
    "Run systemd-tmpfiles --clean for aged temporary files?"
    "Empty the trash?"
    "Clear the npm cache (packages will be re-downloaded when needed)?"
    "Prune unreferenced packages from the pnpm store?"
    "Clear the Bun package cache (packages will be re-downloaded when needed)?"
    "Clear Gradle caches (dependencies will be re-downloaded; offline builds may fail)?"
    "Clear disposable Discord cache directories (skipped while Discord is running)?"
    "Clear disposable Chrome/Chromium cache directories (skipped while a browser is running)?"
    "Uninstall unused Flatpak runtimes (Flatpak previews before removing)?"
    "Remove disabled Snap revisions (listed before removal)?"
)

declare -a SELECTED=()
declare -a SUCCESS_LIST=()
declare -a SKIPPED_LIST=()
declare -a FAILED_LIST=()

# Per-module reporting hand-off: modules set LAST_FREED (bytes, >= 0),
# LAST_SKIP_REASON / LAST_FAIL_REASON before returning 3 (skipped) / 1 (failed).
TOTAL_FREED=0
LAST_FREED=0
LAST_SKIP_REASON=""
LAST_FAIL_REASON=""
ESTIMATE_KNOWN=1
DRY_ESTIMATE_INCOMPLETE=false
START_TIME=$(date +%s)

# Privilege prefix (array): ("sudo") when needed and available, () as root.
declare -a PRIV_PREFIX=()

# Reused by clean_candidate_dirs(): CANDIDATE_DIRS[i] must stay strictly
# under CANDIDATE_ROOTS[i]; RECHECK_APPS names processes re-checked
# immediately before each deletion (app-start race guard).
declare -a CANDIDATE_DIRS=()
declare -a CANDIDATE_ROOTS=()
declare -a RECHECK_APPS=()
GRADLE_HOME_ACTIVE=""

#═══════════════════════════════════════════════════════════════════════════════
# COLOURS (disabled when piped, TERM=dumb, or NO_COLOR is set)
#═══════════════════════════════════════════════════════════════════════════════

USE_COLOR=1
if [[ ! -t 1 || "${TERM:-}" == "dumb" || -n "${NO_COLOR:-}" ]]; then
    USE_COLOR=0
fi

if [[ "$USE_COLOR" -eq 1 ]]; then
    RED='\033[0;31m'
    GREEN='\033[0;32m'
    YELLOW='\033[1;33m'
    BLUE='\033[0;34m'
    CYAN='\033[0;36m'
    MAGENTA='\033[0;35m'
    BOLD='\033[1m'
    DIM='\033[2m'
    NC='\033[0m'
else
    RED='' GREEN='' YELLOW='' BLUE='' CYAN='' MAGENTA='' BOLD='' DIM='' NC=''
fi

#═══════════════════════════════════════════════════════════════════════════════
# LOGGING
# Messages go through printf %s for the text portion so paths containing
# backslashes or spaces cannot be mangled by escape interpretation.
#═══════════════════════════════════════════════════════════════════════════════

log_info() {
    [[ "$QUIET" == true ]] && return 0
    printf '%b[INFO]%s %s\n' "$BLUE$BOLD" "$NC" "$1"
}

log_success() {
    printf '%b[OK]%s %s\n' "$GREEN$BOLD" "$NC" "$1"
}

log_warning() {
    [[ "$QUIET" == true ]] && return 0
    printf '%b[!]%s %s\n' "$YELLOW$BOLD" "$NC" "$1"
}

log_error() {
    printf '%b[X]%s %s\n' "$RED$BOLD" "$NC" "$1" >&2
}

log_skip() {
    printf '%b[SKIP]%s %s\n' "$YELLOW$BOLD" "$NC" "$1"
}

log_verbose() {
    [[ "$VERBOSE" == true && "$QUIET" == false ]] || return 0
    printf '%b    -> %s%s\n' "$DIM" "$1" "$NC"
}

log_operation() {
    [[ "$QUIET" == true ]] && return 0
    printf '%b[>]%s %b%s%s\n' "$MAGENTA$BOLD" "$NC" "$BOLD" "$1" "$NC"
}

print_divider() {
    [[ "$QUIET" == true ]] && return 0
    printf '%b────────────────────────────────────────────────%s\n' "$DIM" "$NC"
}

print_header() {
    [[ "$QUIET" == true ]] && return 0
    if [[ "$USE_COLOR" -eq 1 ]]; then
        clear 2>/dev/null || true
    fi
    printf '%b' "$CYAN$BOLD"
    cat <<'EOF'
    ███████╗██╗  ██╗██╗███████╗██╗     ██████╗
    ██╔════╝██║  ██║██║██╔════╝██║     ██╔══██╗
    ███████╗███████║██║█████╗  ██║     ██║  ██║
    ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║
    ███████║██║  ██║██║███████╗███████╗██████╔╝
    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝
EOF
    printf '%s' "$NC"
    printf '%b    %s%s\n' "$BOLD" "$APP_NAME" "$NC"
    printf '    by %s — %s\n' "$APP_ORG" "$APP_WEBSITE"
    printf '    Version %s | %s License\n\n' "$APP_VERSION" "$APP_LICENSE"
}

print_help() {
    printf '%b' "$CYAN$BOLD"
    cat <<'EOF'
    ███████╗██╗  ██╗██╗███████╗██╗     ██████╗
    ██╔════╝██║  ██║██║██╔════╝██║     ██╔══██╗
    ███████╗███████║██║█████╗  ██║     ██║  ██║
    ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║
    ███████║██║  ██║██║███████╗███████╗██████╔╝
    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝
EOF
    printf '%s\n' "$NC"
    printf '%b%s%s\n' "$BOLD" "$APP_NAME" "$NC"
    printf 'by %s — %s\n' "$APP_ORG" "$APP_WEBSITE"
    printf 'Version %s | %s License\n\n' "$APP_VERSION" "$APP_LICENSE"
    printf '%bUSAGE:%s\n  %s [OPTIONS]\n\n' "$BOLD" "$NC" "$(basename -- "$0")"
    cat <<'EOF'
With no module selected SHIELD-Intelligence Cleaner runs interactively (terminal
required). --dry-run with no module previews the safe default set.

OPTIONS:
  -a, --all            Safe default maintenance (system set below). Does NOT
                       imply --yes: gated modules added explicitly still prompt
  -y, --yes            Automatically confirm selected operations
  -d, --dry-run        Preview only; never modifies anything, never uses sudo
  -v, --verbose        Show command output and per-target details
  -q, --quiet          Suppress informational output (results/summary kept);
                       --quiet takes precedence over --verbose
  -h, --help           Show this help message
  -V, --version        Show version

MODULES:
  --pacman             Prune pacman cache with paccache (keeps 3 versions)
  --yay                Remove AUR build trees under ~/.cache/yay only
  --journal [SIZE]     Vacuum journal to SIZE (default: 200M; suffix K/M/G/T required)
  --thumbnails         Clear ~/.cache/thumbnails contents
  --temp               systemd-tmpfiles --clean scoped to /tmp + /var/tmp rules only
  --trash              Empty trash (confirmation required unless --yes)
  --npm                Clear npm cache
  --pnpm               Prune unreferenced packages from the pnpm store
  --bun                Clear Bun package cache
  --gradle             Clear ~/.gradle/caches (deps re-download; needs care)
  --discord            Clear disposable Discord caches (skipped if running)
  --browser-cache      Clear disposable Chrome/Chromium caches only
                       (never profiles/site data; skipped if browser running)
  --flatpak            Uninstall unused Flatpak runtimes (preview + confirm)
  --snap               Remove disabled Snap revisions only (preview + confirm)

CATEGORIES:
  --system             pacman, yay, journal, thumbnails, temp
  --dev                npm, pnpm, bun, gradle
  --apps               discord, browser-cache

Safety notes:
  * --all is the safe system set only. Trash, developer caches, application
    caches, Flatpak and Snap are never added by --all or a category above
    unless you also select them explicitly (--trash, --npm, --flatpak, ...).
    --all does not imply --yes, so e.g. "--all --flatpak" still previews and
    prompts; only "--all --flatpak --yes" skips that confirmation.
  * --cache was removed in v2.0: blanket deletion of ~/.cache destroyed
    application data. Use the targeted modules above instead.
  * --ram is deprecated: dropping kernel RAM caches does not reclaim disk
    space and is a no-op in v2.0.

EXAMPLES:
  shield-cleaner --all --dry-run          # preview safe maintenance
  shield-cleaner --pacman --yay --yes     # package caches only
  shield-cleaner --journal 500M --dry-run # preview a journal vacuum
  shield-cleaner --dev --yes              # developer caches (explicit)
  shield-cleaner                          # interactive mode
EOF
}

#═══════════════════════════════════════════════════════════════════════════════
# SMALL UTILITIES
#═══════════════════════════════════════════════════════════════════════════════

have_cmd() {
    command -v -- "$1" >/dev/null 2>&1
}

# PIDs of this process and its ancestors, so process detection never
# mistakes the cleaner itself (e.g. invoked via a symlink) for a target.
self_and_ancestor_pids() {
    local pid="$$" ppid
    while [[ "$pid" =~ ^[0-9]+$ && "$pid" -gt 1 ]]; do
        printf '%s\n' "$pid"
        ppid=$(ps -o ppid= -p "$pid" 2>/dev/null | tr -d '[:space:]')
        [[ "$ppid" =~ ^[0-9]+$ ]] || break
        pid="$ppid"
    done
}

# PID list from pgrep minus self/ancestors. Empty result is not an error.
pgrep_filtered() {
    local mode="$1" pattern="$2" pids pid excl
    excl=$(self_and_ancestor_pids)
    if [[ "$mode" == "-ix" ]]; then
        pids=$(pgrep -ix -- "$pattern" 2>/dev/null) || return 1
    else
        pids=$(pgrep -f -- "$pattern" 2>/dev/null) || return 1
    fi
    for pid in $pids; do
        case "
$excl
" in
            *"
$pid
"*) ;;
            *) printf '%s\n' "$pid" ;;
        esac
    done
    return 0
}

# Exact-comm process activity: 0 = active, 1 = none, 2 = detection unavailable.
process_active() {
    have_cmd pgrep || return 2
    local name found
    for name in "$@"; do
        found=$(pgrep_filtered -ix "$name") || continue
        [[ -n "$found" ]] && return 0
    done
    return 1
}

# Full-cmdline process activity (same return convention). The pattern must
# be specific enough not to match this command's own argv beyond self/ancestors.
process_cmdline_active() {
    have_cmd pgrep || return 2
    local found
    found=$(pgrep_filtered -f "$1") || return 1
    [[ -n "$found" ]] && return 0
    return 1
}

# True if any named process (exact, case-insensitive comm) is running.
# Callers that must fail closed check have_cmd pgrep themselves first.
app_running() {
    if process_active "$@"; then
        return 0
    fi
    return 1
}

# Pacman transaction state: 0 = blocked (PACMAN_BLOCK_REASON set),
# 1 = clear, 2 = detection unavailable (also blocked, fail closed).
PACMAN_BLOCK_REASON=""
pacman_transaction_state() {
    PACMAN_BLOCK_REASON=""
    if [[ -e "$PACMAN_DB_LCK" ]]; then
        PACMAN_BLOCK_REASON="pacman lock exists ($PACMAN_DB_LCK)"
        return 0
    fi
    if ! have_cmd pgrep; then
        PACMAN_BLOCK_REASON="process detection unavailable (pgrep missing)"
        return 2
    fi
    process_active pacman
    case $? in
        0) PACMAN_BLOCK_REASON="pacman is running"; return 0 ;;
        2) PACMAN_BLOCK_REASON="process detection unavailable"; return 2 ;;
    esac
    process_active yay
    case $? in
        0) PACMAN_BLOCK_REASON="yay is running"; return 0 ;;
        2) PACMAN_BLOCK_REASON="process detection unavailable"; return 2 ;;
    esac
    return 1
}

# Byte size of a path (0 when missing/unreadable). Never fails the script.
dir_size() {
    local path="$1" size
    [[ -e "$path" || -L "$path" ]] || { printf '0'; return 0; }
    size=$(du -sb -- "$path" 2>/dev/null | awk 'NR == 1 { print $1 }')
    [[ "$size" =~ ^[0-9]+$ ]] || size=0
    printf '%s' "$size"
}

paths_size() {
    local total=0 p s
    for p in "$@"; do
        s=$(dir_size "$p")
        total=$((total + s))
    done
    printf '%s' "$total"
}

format_size() {
    local bytes="$1"
    [[ "$bytes" =~ ^[0-9]+$ ]] || bytes=0
    awk -v b="$bytes" 'BEGIN {
        split("B KiB MiB GiB TiB PiB", unit, " ")
        i = 1
        while (b >= 1024 && i < 6) { b /= 1024; i++ }
        if (i == 1) printf "%dB", b
        else printf "%.2f%s", b, unit[i]
    }'
}

# Returns 0 when resolved $1 is strictly underneath resolved $2.
is_under() {
    local parent_real child_real
    parent_real=$(realpath -m -- "$2" 2>/dev/null) || return 1
    child_real=$(realpath -m -- "$1" 2>/dev/null) || return 1
    [[ "$child_real" == "$parent_real"/* ]]
}

# Validates a directory we are about to empty: exists, is a real directory
# (not a symlink), and resolves strictly under the expected parent.
validate_dir_under() {
    local dir="$1" parent="$2"
    [[ -n "$dir" && "$dir" != "/" ]] || return 1
    [[ -d "$dir" && ! -L "$dir" ]] || return 1
    is_under "$dir" "$parent"
}

# Loads mountpoints from mountinfo into MOUNT_POINTS (canonical, decoded).
# Fails closed (non-zero) when the file is missing/unreadable, empty, or
# any line has fewer than the six leading fields mountinfo guarantees —
# callers must then refuse to delete anything. Device numbers alone
# cannot detect bind mounts (same device as the source), and rm's -x
# only stops at sub-mounts *below* its arguments, so deletion below is
# driven by this table instead. Mountinfo escapes spaces etc. as octal
# (\040); %b decoding restores them.
load_mountpoints() {
    MOUNT_POINTS=()
    [[ -r "$MOUNTINFO_PATH" ]] || return 1
    local line
    local -a fields=()
    while IFS= read -r line || [[ -n "$line" ]]; do
        [[ -z "$line" ]] && continue
        read -ra fields <<<"$line"
        (( ${#fields[@]} >= 6 )) || return 1
        MOUNT_POINTS+=("$(printf '%b' "${fields[4]}")")
    done < "$MOUNTINFO_PATH"
    (( ${#MOUNT_POINTS[@]} > 0 )) || return 1
}

# True if $1 (canonicalised) is a known mountpoint from load_mountpoints.
is_mountpoint_cached() {
    local real mp
    real=$(realpath -- "$1" 2>/dev/null) || return 1
    for mp in "${MOUNT_POINTS[@]}"; do
        [[ "$mp" == "$real" ]] && return 0
    done
    return 1
}

# Recursively removes one directory tree without ever descending into a
# mountpoint at any depth (nested bind mounts included): every directory
# is checked against the loaded mount table before its children are
# touched, symlinks are removed as links (never followed), and a skipped
# mountpoint fails the operation closed (returns 1) instead of deleting
# through the mount or claiming success.
remove_dir_tree() {
    local dir="$1" child rc=0 out
    if is_mountpoint_cached "$dir"; then
        log_verbose "skipping mounted directory: $dir"
        return 1
    fi
    while IFS= read -r -d '' child; do
        out=""
        if [[ -L "$child" ]]; then
            out=$(rm -rf -- "$child" 2>&1) || rc=1
        elif [[ -d "$child" ]]; then
            remove_dir_tree "$child" || rc=1
        else
            out=$(rm -rf -- "$child" 2>&1) || rc=1
        fi
        if [[ -n "$out" ]]; then
            printf '%s\n' "$out" | while IFS= read -r line; do log_verbose "$line"; done
        fi
    done < <(find "$dir" -mindepth 1 -maxdepth 1 -print0 2>/dev/null)
    out=$(rmdir -- "$dir" 2>&1) || rc=1
    if [[ -n "$out" ]]; then
        printf '%s\n' "$out" | while IFS= read -r line; do log_verbose "$line"; done
    fi
    return "$rc"
}

# Removes the top-level entries inside a validated directory. Handles
# spaces and dotfiles via find instead of shell globbing. Mount
# information is loaded (and required) before anything is deleted.
remove_dir_contents() {
    local dir="$1" out rc=0 entry
    if ! load_mountpoints; then
        log_error "cannot read/parse mount information ($MOUNTINFO_PATH); refusing to delete contents of $dir"
        return 1
    fi
    while IFS= read -r -d '' entry; do
        out=""
        if [[ -L "$entry" ]]; then
            # Removing a symlink removes the link itself, never its target.
            out=$(rm -rf -- "$entry" 2>&1) || rc=1
        elif [[ -d "$entry" ]]; then
            remove_dir_tree "$entry" || rc=1
        else
            out=$(rm -rf -- "$entry" 2>&1) || rc=1
        fi
        if [[ -n "$out" ]]; then
            printf '%s\n' "$out" | while IFS= read -r line; do log_verbose "$line"; done
        fi
    done < <(find "$dir" -mindepth 1 -maxdepth 1 -print0 2>/dev/null)
    return "$rc"
}

# Converts a human size ("1.23 MiB", "40M", "512B") to whole bytes using
# 1024-based units. Prints 0 for anything unparseable.
human_to_bytes() {
    awk -v s="$1" 'BEGIN {
        gsub(/ /, "", s)
        mult["B"] = 1; mult["K"] = 1024; mult["KiB"] = 1024
        mult["M"] = 1048576; mult["MiB"] = 1048576
        mult["G"] = 1073741824; mult["GiB"] = 1073741824
        mult["T"] = 1099511627776; mult["TiB"] = 1099511627776
        if (!match(s, /^[0-9]+(\.[0-9]+)?(B|KiB|MiB|GiB|TiB|K|M|G|T)?$/)) { print 0; exit }
        num = s + 0
        unit = s
        sub(/^[0-9.]+/, "", unit)
        if (unit == "") unit = "B"
        if (!(unit in mult)) { print 0; exit }
        printf "%d", num * mult[unit]
    }'
}

# Sets PRIV_PREFIX for privileged module commands. Returns 1 (without sudo
# being available and not root) so the caller can record a clean failure.
build_priv_prefix() {
    PRIV_PREFIX=()
    if [[ "${EUID:-$(id -u)}" -eq 0 ]]; then
        return 0
    fi
    if have_cmd sudo; then
        PRIV_PREFIX=(sudo)
        return 0
    fi
    return 1
}

# Dry-run privilege prerequisite: sets PRIV_PREFIX (array) without ever
# invoking sudo. Returns 0 when the operation could execute (root, or sudo
# present), 1 when it could not. Used to distinguish "would execute" from
# "cannot execute" in previews.
build_priv_prefix_drycheck() {
    PRIV_PREFIX=()
    if [[ "${EUID:-$(id -u)}" -eq 0 ]]; then
        return 0
    fi
    if have_cmd sudo; then
        PRIV_PREFIX=(sudo)
        return 0
    fi
    return 1
}

# Dry-run helper: logs the exact would-execute command text and returns 0,
# or records a skip (return 3 for the caller) when privileges are missing.
dry_privileged_would() {
    local label="$1" cmd_text="$2"
    if build_priv_prefix_drycheck; then
        local prefix=""
        [[ "${#PRIV_PREFIX[@]}" -gt 0 ]] && prefix="sudo "
        log_info "[DRY RUN] Would execute: ${prefix}${cmd_text}"
        return 0
    fi
    note_skip "cannot execute: sudo required but not found" "$label cannot execute: sudo required (as non-root) but not found"
    return 3
}

# Startup path validation (called after argument parsing so --help and
# --version still work with a broken environment):
#   * HOME must be a non-empty absolute path other than "/".
#   * Used XDG_*_HOME variables must be absolute; invalid relative values
#     are unset so the absolute $HOME-based fallback is used — a relative
#     cache path is never resolved against the current directory.
validate_runtime_paths() {
    if [[ -z "${HOME:-}" || "$HOME" != /* || "$HOME" == "/" ]]; then
        printf '%b[X]%s HOME must be set to an absolute path (not empty, relative, or "/"); refusing to continue.%s\n' "$RED$BOLD" "$NC" "$NC" >&2
        exit 2
    fi
    local var val
    for var in XDG_CACHE_HOME XDG_CONFIG_HOME XDG_DATA_HOME XDG_STATE_HOME; do
        val="${!var:-}"
        if [[ -n "$val" && ( "$val" != /* || "$val" == "/" ) ]]; then
            log_warning "Ignoring invalid $var=$val (must be absolute); using the HOME-based default"
            unset "$var"
        fi
    done
}

# Clamped before/after difference; the only way freed space is ever computed.
clamped_freed() {
    local before="$1" after="$2" freed
    [[ "$before" =~ ^[0-9]+$ ]] || before=0
    [[ "$after" =~ ^[0-9]+$ ]] || after=0
    freed=$((before - after))
    (( freed < 0 )) && freed=0
    printf '%s' "$freed"
}

# Confirmation prompt. --yes and interactive pre-selection approve; EOF or a
# closed stdin declines (recorded as skipped, never as consent).
require_confirmation() {
    local prompt="$1" reply=""
    [[ "$AUTO_YES" == true ]] && return 0
    [[ "$INTERACTIVE_MODE" == true ]] && return 0
    printf '%b[?]%s %s %b(y/N)%s: ' "$YELLOW$BOLD" "$NC" "$prompt" "$DIM" "$NC"
    IFS= read -r reply || return 1
    [[ "$reply" =~ ^[Yy]([Ee][Ss])?$ ]]
}

# Confirmation that must happen after a preview list has been shown, even
# when the module was picked in interactive mode (snap revisions).
require_confirmation_after_preview() {
    local prompt="$1" reply=""
    [[ "$AUTO_YES" == true ]] && return 0
    printf '%b[?]%s %s %b(y/N)%s: ' "$YELLOW$BOLD" "$NC" "$prompt" "$DIM" "$NC"
    IFS= read -r reply || return 1
    [[ "$reply" =~ ^[Yy]([Ee][Ss])?$ ]]
}

# Reporting helpers for modules. Caller still performs the bare `return`.
note_skip() {
    LAST_FREED=0
    LAST_SKIP_REASON="$1"
    log_skip "$2"
}
note_fail() {
    LAST_SKIP_REASON=""
    LAST_FAIL_REASON="$1"
    log_error "$2"
}

show_command_verbose() {
    local rendered="" arg
    for arg in "$@"; do
        rendered+="$(printf '%q ' "$arg")"
    done
    log_verbose "run: $rendered"
}

# Prints captured command output line-by-line in verbose mode only.
show_output_verbose() {
    local out="$1" line
    [[ -z "$out" ]] && return 0
    while IFS= read -r line; do
        log_verbose "$line"
    done <<EOF
$out
EOF
}

# Interrupt handling: stop starting new operations and exit 130. Commands
# run in the terminal's foreground process group receive the same signal
# directly; a signal sent only to this script takes effect at the next
# wait/read boundary.
# shellcheck disable=SC2329 # invoked indirectly via the trap below, not by name
on_interrupt() {
    printf '\n%b[!] Interrupted; no further operations will run.%s\n' "$YELLOW$BOLD" "$NC" >&2
    exit 130
}
trap on_interrupt INT TERM

#═══════════════════════════════════════════════════════════════════════════════
# CANDIDATE-DIRECTORY ENGINE (thumbnails, yay, gradle, trash fallback,
# discord, browser-cache)
#
# CANDIDATE_DIRS holds validated directories; only their *contents* are
# removed. Sets LAST_FREED from a clamped before/after measurement.
# Returns 0 done, 3 nothing found, 1 at least one removal failed.
# Dry-run is handled here so no caller can accidentally modify in dry-run.
#═══════════════════════════════════════════════════════════════════════════════

clean_candidate_dirs() {
    local label="$1"
    local -a existing=() existing_roots=()
    local d root before after rc=0 freed aborted=0 i

    # Filter to real directories and remember each candidate's approved
    # root (parallel arrays). A candidate without a root is dropped, not
    # trusted.
    for i in "${!CANDIDATE_DIRS[@]}"; do
        d="${CANDIDATE_DIRS[$i]}"
        root="${CANDIDATE_ROOTS[$i]:-}"
        [[ -n "$root" && -d "$d" && ! -L "$d" ]] || continue
        existing+=("$d")
        existing_roots+=("$root")
    done

    LAST_FREED=0
    if [[ "${#existing[@]}" -eq 0 ]]; then
        note_skip "nothing to clean" "$label: nothing to clean"
        return 3
    fi

    before=$(paths_size "${existing[@]}")

    if [[ "$DRY_RUN" == true ]]; then
        local p
        for p in "${existing[@]}"; do
            log_info "[DRY RUN] $label would clear contents of: $p ($(format_size "$(dir_size "$p")"))"
        done
        log_info "[DRY RUN] $label estimated: $(format_size "$before")"
        # In dry-run the dispatcher sums LAST_FREED as the estimated total.
        LAST_FREED="$before"
        return 0
    fi

    local target app
    for i in "${!existing[@]}"; do
        target="${existing[$i]}"
        root="${existing_roots[$i]}"

        # App-start race guard: re-check before every deletion.
        if [[ "${#RECHECK_APPS[@]}" -gt 0 ]]; then
            for app in "${RECHECK_APPS[@]}"; do
                if process_active "$app"; then
                    aborted=1
                    break
                fi
            done
            [[ "$aborted" -eq 1 ]] && break
        fi

        # Revalidate containment immediately before deletion (TOCTOU guard).
        if ! validate_dir_under "$target" "$root"; then
            log_error "$label: refusing unsafe path at deletion time: $target"
            rc=1
            continue
        fi

        log_verbose "clearing contents of $target"
        if ! remove_dir_contents "$target"; then
            rc=1
        fi
    done

    after=$(paths_size "${existing[@]}")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"

    if [[ "$aborted" -eq 1 ]]; then
        LAST_SKIP_REASON="application started during cleanup; remaining targets skipped"
        LAST_FREED="$freed"
        log_skip "$label skipped remaining targets: application started (freed $(format_size "$freed") so far)"
        return 3
    fi
    if [[ "$rc" -eq 0 ]]; then
        log_success "$label cleaned (freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "removal failed for at least one entry" "$label failed (freed $(format_size "$freed") so far)"
    return 1
}

#═══════════════════════════════════════════════════════════════════════════════
# SYSTEM MODULES
#═══════════════════════════════════════════════════════════════════════════════

# Returns 0 (and records the skip) when a pacman transaction is active,
# the pacman lock exists, or detection is unavailable — fail closed.
pacman_transaction_blocked() {
    local label="$1" st
    pacman_transaction_state
    st=$?
    if [[ "$st" -ne 1 ]]; then
        note_skip "$PACMAN_BLOCK_REASON" "$label skipped: $PACMAN_BLOCK_REASON"
        return 0
    fi
    return 1
}

clean_pacman() {
    local label="Pacman cache"
    local pkgdir="/var/cache/pacman/pkg"
    local before after freed rc out last_line saved

    LAST_FREED=0
    log_operation "$label"
    before=$(dir_size "$pkgdir")
    log_info "Detected $pkgdir: $(format_size "$before") (keeps newest $PACCACHE_KEEP versions of each package)"

    # Transaction protection, checked before any probe or cleanup and
    # again immediately before the real privileged invocation below.
    if pacman_transaction_blocked "$label"; then
        return 3
    fi

    if have_cmd paccache; then
        if [[ "$DRY_RUN" == true ]]; then
            out=$(paccache -d -k "$PACCACHE_KEEP" 2>&1)
            show_output_verbose "$out"
            last_line=$(printf '%s\n' "$out" | tail -n 1)
            [[ -n "$last_line" ]] && log_info "[DRY RUN] paccache -d: $last_line"
            saved=$(printf '%s\n' "$out" | grep -oE 'disk space saved: [^)]+' | tail -n 1 | sed 's/^disk space saved: //')
            if [[ -n "$saved" ]]; then
                LAST_FREED=$(human_to_bytes "$saved")
            else
                ESTIMATE_KNOWN=0
            fi
            dry_privileged_would "$label" "paccache -r -k $PACCACHE_KEEP" || return 3
            return 0
        fi
        if ! build_priv_prefix; then
            note_fail "sudo is required but was not found" "$label failed: sudo required (as non-root) but not found"
            return 1
        fi
        if pacman_transaction_blocked "$label"; then
            return 3
        fi
        show_command_verbose "${PRIV_PREFIX[@]}" paccache -r -k "$PACCACHE_KEEP"
        out=$("${PRIV_PREFIX[@]}" paccache -r -k "$PACCACHE_KEEP" 2>&1)
        rc=$?
        show_output_verbose "$out"
    else
        # Conservative fallback: a single -Sc removes only versions that are
        # neither installed nor in any local repository. Never the nuclear
        # double-clean mode that wipes every cached package.
        if [[ "$DRY_RUN" == true ]]; then
            log_warning "paccache not found; fallback would use a conservative pacman -Sc"
            ESTIMATE_KNOWN=0
            dry_privileged_would "$label" "pacman -Sc --noconfirm" || return 3
            return 0
        fi
        if ! build_priv_prefix; then
            note_fail "sudo is required but was not found" "$label failed: sudo required (as non-root) but not found"
            return 1
        fi
        if pacman_transaction_blocked "$label"; then
            return 3
        fi
        show_command_verbose "${PRIV_PREFIX[@]}" pacman -Sc --noconfirm
        out=$("${PRIV_PREFIX[@]}" pacman -Sc --noconfirm 2>&1)
        rc=$?
        show_output_verbose "$out"
    fi

    after=$(dir_size "$pkgdir")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"
    if [[ "$rc" -eq 0 ]]; then
        log_success "$label cleaned (freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "pacman cache command exited $rc" "$label failed (exit $rc; freed $(format_size "$freed") so far)"
    return 1
}

clean_yay() {
    local label="Yay cache"
    local cache_root="${XDG_CACHE_HOME:-$HOME/.cache}"
    local yay_dir="$cache_root/yay"
    local before rc

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd yay; then
        note_skip "yay command not found" "$label skipped: yay not found"
        return 3
    fi
    # Fail closed when process detection is unavailable, and never clean
    # while a pacman/yay transaction is active (lock or live process).
    if ! have_cmd pgrep; then
        note_skip "cannot verify no active transaction (pgrep missing)" "$label skipped: pgrep not found, cannot verify transaction state"
        return 3
    fi
    if pacman_transaction_blocked "$label"; then
        return 3
    fi
    if [[ ! -d "$yay_dir" ]]; then
        note_skip "no yay cache directory" "$label skipped: $yay_dir does not exist"
        return 3
    fi
    if ! validate_dir_under "$yay_dir" "$cache_root"; then
        note_skip "yay cache path failed safety validation" "$label skipped: unsafe cache path refused"
        return 3
    fi

    # Targeted cleanup of yay's own build cache only. This module never
    # touches the pacman cache (that is --pacman/paccache's job, once).
    log_info "Targeted cleanup: removes contents of $yay_dir (downloaded AUR sources and build trees; the next build re-downloads/re-clones). Pacman cache is not touched here."
    before=$(dir_size "$yay_dir")
    log_info "Detected $yay_dir: $(format_size "$before")"

    CANDIDATE_DIRS=("$yay_dir")
    CANDIDATE_ROOTS=("$cache_root")
    RECHECK_APPS=()
    clean_candidate_dirs "$label"
    rc=$?
    # clean_candidate_dirs already logged the outcome; refresh LAST_FREED
    # (remove_dir_contents path kept it). Nothing further to measure.
    return "$rc"
}

clean_journal() {
    local label="System journal"
    local journal_dir="/var/log/journal"
    local before after freed rc out reported

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd journalctl; then
        note_skip "journalctl not found" "$label skipped: journalctl not found"
        return 3
    fi

    before=$(dir_size "$journal_dir")
    log_info "Detected $journal_dir: $(format_size "$before"); would vacuum to $JOURNAL_SIZE"

    if [[ "$DRY_RUN" == true ]]; then
        out=$(journalctl --disk-usage 2>&1)
        show_output_verbose "$out"
        [[ -n "$out" ]] && log_info "[DRY RUN] $out"
        # Approximate estimate: current usage above the vacuum target.
        local usage_human current_bytes target_bytes
        usage_human=$(printf '%s\n' "$out" | grep -oE 'take up [0-9]+(\.[0-9]+)? ?[A-Za-z]*' | sed 's/^take up //' | tail -n 1)
        current_bytes=$(human_to_bytes "$usage_human")
        target_bytes=$(human_to_bytes "$JOURNAL_SIZE")
        if [[ "$current_bytes" -gt 0 ]]; then
            LAST_FREED=$((current_bytes > target_bytes ? current_bytes - target_bytes : 0))
            log_info "[DRY RUN] Estimated journal freed: approx. $(format_size "$LAST_FREED")"
        else
            ESTIMATE_KNOWN=0
        fi
        dry_privileged_would "$label" "journalctl --vacuum-size=$JOURNAL_SIZE --no-pager" || return 3
        return 0
    fi

    if ! build_priv_prefix; then
        note_fail "sudo is required but was not found" "$label failed: sudo required (as non-root) but not found"
        return 1
    fi
    show_command_verbose "${PRIV_PREFIX[@]}" journalctl --vacuum-size="$JOURNAL_SIZE" --no-pager
    out=$("${PRIV_PREFIX[@]}" journalctl --vacuum-size="$JOURNAL_SIZE" --no-pager 2>&1)
    rc=$?
    show_output_verbose "$out"

    after=$(dir_size "$journal_dir")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"

    if [[ "$rc" -eq 0 ]]; then
        reported=$(printf '%s\n' "$out" | grep -oE 'freed [0-9]+(\.[0-9]+)?[KMGT]i?B?' | tail -n 1)
        if [[ -n "$reported" && "$freed" -eq 0 ]]; then
            log_success "$label vacuumed to $JOURNAL_SIZE (journalctl $reported; measured freed 0B as invoking user — journal dir measurement may be partial)"
        elif [[ -n "$reported" ]]; then
            log_success "$label vacuumed to $JOURNAL_SIZE (journalctl $reported; measured freed $(format_size "$freed"))"
        else
            log_success "$label vacuumed to $JOURNAL_SIZE (measured freed $(format_size "$freed"))"
        fi
        return 0
    fi
    note_fail "journalctl exited $rc" "$label failed (exit $rc; measured freed $(format_size "$freed") so far)"
    return 1
}

clean_thumbnails() {
    local label="Thumbnail cache"
    local cache_root="${XDG_CACHE_HOME:-$HOME/.cache}"
    local thumb_dir="$cache_root/thumbnails"

    LAST_FREED=0
    log_operation "$label"

    if [[ ! -d "$thumb_dir" ]]; then
        note_skip "no thumbnail cache" "$label skipped: $thumb_dir does not exist"
        return 3
    fi
    if ! validate_dir_under "$thumb_dir" "$cache_root"; then
        note_skip "thumbnail path failed safety validation" "$label skipped: unsafe cache path refused"
        return 3
    fi
    log_info "Detected $thumb_dir: $(format_size "$(dir_size "$thumb_dir")")"
    CANDIDATE_DIRS=("$thumb_dir")
    CANDIDATE_ROOTS=("$cache_root")
    RECHECK_APPS=()
    clean_candidate_dirs "$label"
    return $?
}

clean_temp() {
    local label="Temporary files"
    local before after freed rc_system=0 rc_user=0 rc out count

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd systemd-tmpfiles; then
        note_skip "systemd-tmpfiles not found" "$label skipped: systemd-tmpfiles not found (refusing indiscriminate deletion)"
        return 3
    fi

    before=$(paths_size /tmp /var/tmp)
    log_info "Detected /tmp + /var/tmp: $(format_size "$before"); age-based rules for /tmp and /var/tmp only decide what is removed"

    if [[ "$DRY_RUN" == true ]]; then
        # Estimate from the sizes of the paths systemd-tmpfiles would remove
        # (quoted in its dry-run output). Measurement only; nothing deleted.
        # System scope is deliberately restricted with --prefix to the /tmp
        # and /var/tmp rules: a plain system-wide --clean would also process
        # unrelated rules (e.g. /var/cache/man), which is out of scope here.
        local estimate=0 tpath tline
        out=$(systemd-tmpfiles --clean --dry-run --prefix=/tmp --prefix=/var/tmp 2>&1)
        count=$(printf '%s\n' "$out" | grep -c . || true)
        show_output_verbose "$out"
        log_info "[DRY RUN] systemd-tmpfiles --clean (--prefix=/tmp --prefix=/var/tmp) would act on $count entr$([ "$count" -eq 1 ] && printf 'y' || printf 'ies') (system rules, scoped)"
        while IFS= read -r tline; do
            if [[ "$tline" =~ \"([^\"]+)\" ]]; then
                tpath="${BASH_REMATCH[1]}"
                [[ -e "$tpath" || -L "$tpath" ]] && estimate=$((estimate + $(dir_size "$tpath")))
            fi
        done <<<"$out"
        # User pass is intentionally broader than the scoped system pass:
        # it processes all user tmpfiles rules (on this system: the
        # $XDG_RUNTIME_DIR/varlink rules from user-tmpfiles.d; user-local
        # configs may add their own paths). Preview and execution use the
        # identical --user command, so their scopes always match.
        out=$(systemd-tmpfiles --clean --user --dry-run 2>&1)
        count=$(printf '%s\n' "$out" | grep -c . || true)
        show_output_verbose "$out"
        log_info "[DRY RUN] systemd-tmpfiles --clean --user would act on $count entr$([ "$count" -eq 1 ] && printf 'y' || printf 'ies')"
        while IFS= read -r tline; do
            if [[ "$tline" =~ \"([^\"]+)\" ]]; then
                tpath="${BASH_REMATCH[1]}"
                [[ -e "$tpath" || -L "$tpath" ]] && estimate=$((estimate + $(dir_size "$tpath")))
            fi
        done <<<"$out"
        LAST_FREED="$estimate"
        log_info "[DRY RUN] Estimated temporary files freed: approx. $(format_size "$estimate")"
        dry_privileged_would "$label" "systemd-tmpfiles --clean --prefix=/tmp --prefix=/var/tmp && systemd-tmpfiles --clean --user" || return 3
        return 0
    fi

    if ! build_priv_prefix; then
        note_fail "sudo is required but was not found" "$label failed: sudo required (as non-root) but not found"
        return 1
    fi
    # System part is scoped to the /tmp and /var/tmp rules only (see the
    # dry-run note above); the user part below keeps its full user rules.
    show_command_verbose "${PRIV_PREFIX[@]}" systemd-tmpfiles --clean --prefix=/tmp --prefix=/var/tmp
    out=$("${PRIV_PREFIX[@]}" systemd-tmpfiles --clean --prefix=/tmp --prefix=/var/tmp 2>&1)
    rc_system=$?
    show_output_verbose "$out"

    show_command_verbose systemd-tmpfiles --clean --user
    out=$(systemd-tmpfiles --clean --user 2>&1)
    rc_user=$?
    show_output_verbose "$out"

    after=$(paths_size /tmp /var/tmp)
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"

    rc=0
    [[ "$rc_system" -ne 0 || "$rc_user" -ne 0 ]] && rc=1
    if [[ "$rc" -eq 0 ]]; then
        log_success "$label cleaned by systemd-tmpfiles age rules (measured freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "systemd-tmpfiles exited (system=$rc_system user=$rc_user)" "$label failed (system=$rc_system user=$rc_user; measured freed $(format_size "$freed") so far)"
    return 1
}

clean_trash() {
    local label="Trash"
    local data_home="${XDG_DATA_HOME:-$HOME/.local/share}"
    local trash_dir="$data_home/Trash"
    local before after freed rc out

    LAST_FREED=0
    log_operation "$label"

    if [[ ! -d "$trash_dir" ]]; then
        note_skip "no trash directory" "$label skipped: $trash_dir does not exist"
        return 3
    fi
    # A symlinked Trash directory is refused outright (its target could be
    # any directory; payloads must live under the real XDG Trash dir).
    if [[ -L "$trash_dir" ]]; then
        note_skip "Trash is a symlink" "$label skipped: $trash_dir is a symlink; refusing"
        return 3
    fi
    # Pin the resolved Trash path to the resolved XDG data-home Trash path.
    local resolved_trash expected_trash
    resolved_trash=$(realpath -- "$trash_dir" 2>/dev/null)
    expected_trash=$(realpath -m -- "$data_home/Trash" 2>/dev/null)
    if [[ -z "$resolved_trash" || "$resolved_trash" != "$expected_trash" ]] || ! validate_dir_under "$trash_dir" "$data_home"; then
        note_skip "Trash path escapes the XDG data directory" "$label skipped: unsafe Trash path refused"
        return 3
    fi
    trash_dir="$resolved_trash"

    before=$(dir_size "$trash_dir")
    log_info "Detected $trash_dir: $(format_size "$before")"

    if [[ "$DRY_RUN" == true ]]; then
        LAST_FREED="$before"
        if have_cmd gio; then
            log_info "[DRY RUN] Would run: gio trash --empty (falling back to Trash/files + Trash/info contents if gio is unavailable)"
        else
            log_info "[DRY RUN] Would clear contents of Trash/files and Trash/info (gio not available)"
        fi
        return 0
    fi

    if ! require_confirmation "Empty the trash ($(format_size "$before")) permanently?"; then
        note_skip "not confirmed" "$label skipped: not confirmed"
        return 3
    fi

    # Prefer gio (it also covers trash on other mounts), but gio shells out
    # to a GVfs backend that is absent on some systems and fails there with
    # "Operation not supported". Never let that sink the module: fall back
    # to clearing only the validated XDG Trash files/ and info/ payloads.
    rc=0
    if have_cmd gio; then
        show_command_verbose gio trash --empty
        out=$(gio trash --empty 2>&1)
        rc=$?
        show_output_verbose "$out"
        if [[ "$rc" -eq 0 ]]; then
            after=$(dir_size "$trash_dir")
            freed=$(clamped_freed "$before" "$after")
            LAST_FREED="$freed"
            log_success "$label emptied via gio (freed $(format_size "$freed"))"
            return 0
        fi
        log_warning "gio trash failed (exit $rc); falling back to XDG Trash contents in $trash_dir"
        rc=0
    fi

    CANDIDATE_DIRS=()
    local sub
    for sub in files info; do
        if validate_dir_under "$trash_dir/$sub" "$trash_dir"; then
            CANDIDATE_DIRS+=("$trash_dir/$sub")
        fi
    done
    if [[ "${#CANDIDATE_DIRS[@]}" -eq 0 ]]; then
        note_skip "no Trash files/info directories" "$label skipped: no Trash/files or Trash/info payloads"
        return 3
    fi
    for sub in "${CANDIDATE_DIRS[@]}"; do
        # Revalidate immediately before deletion (TOCTOU guard).
        if ! validate_dir_under "$sub" "$trash_dir"; then
            log_error "$label: refusing unsafe path at deletion time: $sub"
            rc=1
            continue
        fi
        if ! remove_dir_contents "$sub"; then
            rc=1
        fi
    done
    after=$(dir_size "$trash_dir")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"
    if [[ "$rc" -eq 0 ]]; then
        log_success "$label emptied (freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "XDG trash removal failed" "$label failed (freed $(format_size "$freed") so far)"
    return 1
}

#═══════════════════════════════════════════════════════════════════════════════
# DEVELOPER MODULES
#═══════════════════════════════════════════════════════════════════════════════

# Validates a tool-reported cache path before measuring it: absolute, not
# "/", not "$HOME" itself, and not the literal string "undefined".
valid_tool_cache_path() {
    local p="$1"
    [[ -n "$p" && "$p" == /* && "$p" != "/" && "$p" != "$HOME" && "$p" != "undefined" ]]
}

# Policy for tool-reported cache/store paths (npm/pnpm/bun): in addition to
# the basic validity check, the resolved path must sit under the effective
# HOME, the passwd-derived home, or an XDG base directory. This refuses
# paths a stray tool config might point at system locations (e.g. /etc),
# and keeps a fixture-HOME run from silently acting on arbitrary paths.
# Limitation (fail closed): a legitimately custom store outside all of
# these roots is refused rather than cleaned.
tool_cache_path_allowed() {
    local p="$1" passwd_home="" root
    valid_tool_cache_path "$p" || return 1
    if is_under "$p" "$HOME"; then
        return 0
    fi
    if have_cmd getent; then
        passwd_home=$(getent passwd "$(id -u)" 2>/dev/null | cut -d: -f6)
        if [[ -n "$passwd_home" && "$passwd_home" != "/" ]] && is_under "$p" "$passwd_home"; then
            return 0
        fi
    fi
    for root in "${XDG_CACHE_HOME:-}" "${XDG_DATA_HOME:-}" "${XDG_CONFIG_HOME:-}" "${XDG_STATE_HOME:-}"; do
        if [[ -n "$root" ]] && is_under "$p" "$root"; then
            return 0
        fi
    done
    return 1
}

clean_npm() {
    local label="npm cache"
    local cache_dir target before after freed rc out

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd npm; then
        note_skip "npm not found" "$label skipped: npm not found"
        return 3
    fi

    cache_dir=$(npm config get cache 2>/dev/null | tail -n 1)
    if ! tool_cache_path_allowed "$cache_dir"; then
        note_fail "could not determine a safe npm cache path" "$label failed: unsafe/unreadable npm cache path reported"
        return 1
    fi

    target="$cache_dir"
    [[ -d "$cache_dir/_cacache" ]] && target="$cache_dir/_cacache"
    before=$(dir_size "$target")
    log_info "Detected npm cache $target: $(format_size "$before")"

    if [[ "$DRY_RUN" == true ]]; then
        LAST_FREED="$before"
        log_info "[DRY RUN] Would run: npm cache clean --force"
        log_warning "Packages will need to be re-downloaded on next install."
        return 0
    fi

    show_command_verbose npm cache clean --force
    out=$(npm cache clean --force 2>&1)
    rc=$?
    show_output_verbose "$out"
    after=$(dir_size "$target")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"
    if [[ "$rc" -eq 0 ]]; then
        log_success "$label cleaned (freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "npm cache clean exited $rc" "$label failed (exit $rc; freed $(format_size "$freed") so far)"
    return 1
}

clean_pnpm() {
    local label="pnpm store"
    local store before after freed rc out

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd pnpm; then
        note_skip "pnpm not found" "$label skipped: pnpm not found"
        return 3
    fi

    store=$(pnpm store path 2>/dev/null | tail -n 1)
    if ! tool_cache_path_allowed "$store"; then
        note_fail "could not determine a safe pnpm store path" "$label failed: unsafe/unreadable pnpm store path reported"
        return 1
    fi

    before=$(dir_size "$store")
    log_info "Detected pnpm store $store: $(format_size "$before") (prune removes unreferenced packages only)"

    if [[ "$DRY_RUN" == true ]]; then
        ESTIMATE_KNOWN=0
        log_info "[DRY RUN] Would run: pnpm store prune (amount freed cannot be estimated without pruning)"
        return 0
    fi

    show_command_verbose pnpm store prune
    out=$(pnpm store prune 2>&1)
    rc=$?
    show_output_verbose "$out"
    after=$(dir_size "$store")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"
    if [[ "$rc" -eq 0 ]]; then
        log_success "$label pruned (freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "pnpm store prune exited $rc" "$label failed (exit $rc; freed $(format_size "$freed") so far)"
    return 1
}

clean_bun() {
    local label="Bun cache"
    local cache_dir before after freed rc out probe_rc

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd bun; then
        note_skip "bun not found" "$label skipped: bun not found"
        return 3
    fi

    cache_dir=$(bun pm cache 2>/dev/null | tail -n 1 | tr -d '\r' | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')
    if ! tool_cache_path_allowed "$cache_dir"; then
        note_fail "could not determine a safe Bun cache path" "$label failed: unsafe/unreadable Bun cache path reported"
        return 1
    fi

    before=$(dir_size "$cache_dir")
    log_info "Detected Bun cache $cache_dir: $(format_size "$before")"

    # Feature-probe with the tool's own dry-run first: older Bun versions
    # lack `bun pm cache rm` and must degrade to a skip, not a failure.
    out=$(bun pm cache rm --dry-run 2>&1)
    probe_rc=$?
    if [[ "$probe_rc" -ne 0 ]]; then
        note_skip "installed Bun does not support 'bun pm cache rm'" "$label skipped: 'bun pm cache rm' unsupported by installed Bun"
        return 3
    fi

    if [[ "$DRY_RUN" == true ]]; then
        LAST_FREED="$before"
        show_output_verbose "$out"
        log_info "[DRY RUN] Would run: bun pm cache rm"
        log_warning "Packages will need to be re-downloaded on next install."
        return 0
    fi

    show_command_verbose bun pm cache rm
    out=$(bun pm cache rm 2>&1)
    rc=$?
    show_output_verbose "$out"
    after=$(dir_size "$cache_dir")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"
    if [[ "$rc" -eq 0 ]]; then
        log_success "$label cleaned (freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "bun pm cache rm exited $rc" "$label failed (exit $rc; freed $(format_size "$freed") so far)"
    return 1
}

# Gradle daemon/build activity: 0 = active, 1 = none, 2 = unavailable.
# A Gradle daemon is a Java process whose cmdline carries the daemon main
# class (org.gradle.launcher.daemon.bootstrap.GradleDaemon); a client
# wrapper shows up as an exact "gradle" process. As a second signal, any
# held Gradle lock file under daemon/ or the cache journal (probed with
# flock -n when available) also means "active". Conservative by design:
# a daemon for any user home blocks cleanup.
gradle_build_state() {
    if ! have_cmd pgrep; then
        return 2
    fi
    process_cmdline_active 'org\.gradle\.launcher\.daemon\.bootstrap\.GradleDaemon'
    case $? in
        0) return 0 ;;
        2) return 2 ;;
    esac
    process_active gradle
    case $? in
        0) return 0 ;;
        2) return 2 ;;
    esac
    if have_cmd flock; then
        local lock_file
        while IFS= read -r -d '' lock_file; do
            if ! flock -n -- "$lock_file" true 2>/dev/null; then
                return 0
            fi
        done < <(find "$GRADLE_HOME_ACTIVE/daemon" "$GRADLE_HOME_ACTIVE/caches/journal-1" -name '*.lock' -print0 2>/dev/null)
    fi
    return 1
}

clean_gradle() {
    local label="Gradle caches"
    local gradle_home gradle_dir

    LAST_FREED=0
    log_operation "$label"

    log_warning "Gradle caches hold downloaded dependencies and build transforms."
    log_warning "Clearing them forces re-downloads on the next build and can break offline builds."

    if [[ -n "${GRADLE_USER_HOME:-}" ]]; then
        if [[ "$GRADLE_USER_HOME" != /* ]]; then
            note_skip "GRADLE_USER_HOME is not absolute" "$label skipped: GRADLE_USER_HOME must be an absolute path"
            return 3
        fi
        gradle_home="$GRADLE_USER_HOME"
    else
        gradle_home="$HOME/.gradle"
    fi
    gradle_dir="$gradle_home/caches"
    GRADLE_HOME_ACTIVE="$gradle_home"

    if [[ ! -d "$gradle_dir" ]]; then
        note_skip "no Gradle cache directory" "$label skipped: $gradle_dir does not exist"
        return 3
    fi
    if ! validate_dir_under "$gradle_dir" "$gradle_home"; then
        note_skip "Gradle cache path failed safety validation" "$label skipped: unsafe cache path refused"
        return 3
    fi

    # Active-build protection (also in dry-run, so the preview is honest).
    # Fails closed when detection is unavailable.
    local gstate
    gradle_build_state
    gstate=$?
    if [[ "$gstate" -eq 0 ]]; then
        note_skip "active Gradle daemon/build detected" "$label skipped: active Gradle daemon/build detected (stop it first)"
        return 3
    elif [[ "$gstate" -eq 2 ]]; then
        note_skip "cannot verify Gradle daemon state (pgrep missing)" "$label skipped: pgrep not found, cannot verify Gradle daemon state"
        return 3
    fi

    log_info "Detected $gradle_dir: $(format_size "$(dir_size "$gradle_dir")")"

    if [[ "$DRY_RUN" == false ]]; then
        if ! require_confirmation "Clear Gradle caches in $gradle_dir? Dependencies will be re-downloaded."; then
            note_skip "not confirmed" "$label skipped: not confirmed"
            return 3
        fi
    fi

    CANDIDATE_DIRS=("$gradle_dir")
    CANDIDATE_ROOTS=("$gradle_home")
    RECHECK_APPS=()
    clean_candidate_dirs "$label"
    return $?
}

#═══════════════════════════════════════════════════════════════════════════════
# APPLICATION MODULES
#═══════════════════════════════════════════════════════════════════════════════

# Disposable directory names for Discord (verified against a native Linux
# install). Anything else in the Discord profile — IndexedDB, Service
# Worker, Local/Session Storage, WebStorage, blob_storage — is site/session
# data and is deliberately absent from this list.
readonly -a DISCORD_CACHE_NAMES=("Cache" "Code Cache" "GPUCache" "DawnGraphiteCache" "DawnWebGPUCache")

# Disposable directory names for Chrome/Chromium profiles. Exactly these
# names, directly under a profile directory (or the shader-cache names
# directly under the config root). IndexedDB, "Service Worker", "File
# System", Storage, Sessions, Local Storage, etc. can never match.
readonly -a BROWSER_CACHE_NAMES=("Cache" "Code Cache" "GPUCache" "DawnGraphiteCache" "DawnWebGPUCache")
readonly -a BROWSER_ROOT_CACHE_NAMES=("GrShaderCache" "GraphiteDawnCache")

clean_discord() {
    local label="Discord cache"
    local config_home="${XDG_CONFIG_HOME:-$HOME/.config}"
    local -a roots=("$config_home/discord" "$config_home/Discord")
    local root name candidate

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd pgrep; then
        note_skip "cannot verify Discord is not running (pgrep missing)" "$label skipped: pgrep not found, cannot verify Discord state"
        return 3
    fi
    if app_running discord; then
        note_skip "Discord is currently running" "$label skipped: Discord is running (close it first; nothing was killed)"
        return 3
    fi

    CANDIDATE_DIRS=()
    CANDIDATE_ROOTS=()
    RECHECK_APPS=(discord)
    for root in "${roots[@]}"; do
        [[ -d "$root" && ! -L "$root" ]] || continue
        for name in "${DISCORD_CACHE_NAMES[@]}"; do
            candidate="$root/$name"
            if [[ -d "$candidate" && ! -L "$candidate" ]] && validate_dir_under "$candidate" "$root"; then
                CANDIDATE_DIRS+=("$candidate")
                CANDIDATE_ROOTS+=("$root")
            fi
        done
    done

    if [[ "${#CANDIDATE_DIRS[@]}" -eq 0 ]]; then
        note_skip "no disposable Discord caches found" "$label skipped: no disposable Discord cache directories found"
        return 3
    fi

    log_info "Only disposable caches are targeted (Cache, Code Cache, GPU/shader caches); IndexedDB, Service Worker and session storage are never touched."
    clean_candidate_dirs "$label"
    return $?
}

# Appends validated disposable-cache candidates under one browser root
# (a config root or a cache root) to CANDIDATE_DIRS.
collect_browser_candidates() {
    local browser_root="$1"
    local profile name candidate
    [[ -d "$browser_root" && ! -L "$browser_root" ]] || return 0

    # Top-level shader caches directly under the config root.
    for name in "${BROWSER_ROOT_CACHE_NAMES[@]}"; do
        candidate="$browser_root/$name"
        if [[ -d "$candidate" && ! -L "$candidate" ]] && validate_dir_under "$candidate" "$browser_root"; then
            CANDIDATE_DIRS+=("$candidate")
            CANDIDATE_ROOTS+=("$browser_root")
        fi
    done

    # Per-profile disposable caches. Profile dirs come from find (no
    # globbing), so names containing spaces are handled safely, and
    # symlinked profiles (find -type d does not follow them) are ignored.
    while IFS= read -r -d '' profile; do
        for name in "${BROWSER_CACHE_NAMES[@]}"; do
            candidate="$profile/$name"
            if [[ -d "$candidate" && ! -L "$candidate" ]] && validate_dir_under "$candidate" "$browser_root"; then
                CANDIDATE_DIRS+=("$candidate")
                CANDIDATE_ROOTS+=("$browser_root")
            fi
        done
    done < <(find "$browser_root" -mindepth 1 -maxdepth 1 -type d -print0 2>/dev/null)
}

clean_browser_cache() {
    local label="Browser cache"
    local config_home="${XDG_CONFIG_HOME:-$HOME/.config}"
    local cache_home="${XDG_CACHE_HOME:-$HOME/.cache}"
    local -a roots=(
        "$config_home/google-chrome" "$cache_home/google-chrome"
        "$config_home/chromium" "$cache_home/chromium"
    )
    local root

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd pgrep; then
        note_skip "cannot verify browser state (pgrep missing)" "$label skipped: pgrep not found, cannot verify Chrome/Chromium state"
        return 3
    fi
    if app_running chrome chromium; then
        note_skip "Chrome/Chromium is currently running" "$label skipped: Chrome/Chromium is running (close it first; nothing was killed)"
        return 3
    fi

    CANDIDATE_DIRS=()
    CANDIDATE_ROOTS=()
    RECHECK_APPS=(chrome chromium)
    for root in "${roots[@]}"; do
        collect_browser_candidates "$root"
    done

    if [[ "${#CANDIDATE_DIRS[@]}" -eq 0 ]]; then
        note_skip "no disposable browser caches found" "$label skipped: no disposable Chrome/Chromium cache directories found"
        return 3
    fi

    log_info "Only disposable cache directories are targeted (Cache, Code Cache, GPU/shader caches); profiles, IndexedDB, Service Workers, File System storage and site data are never touched."
    clean_candidate_dirs "$label"
    return $?
}

#═══════════════════════════════════════════════════════════════════════════════
# PACKAGE MANAGER MODULES REQUIRING PREVIEW + CONFIRMATION
#═══════════════════════════════════════════════════════════════════════════════

clean_flatpak() {
    local label="Flatpak unused"
    local data_home="${XDG_DATA_HOME:-$HOME/.local/share}"
    local before after freed rc out preview_rc line inst_rc

    LAST_FREED=0
    ESTIMATE_KNOWN=0
    log_operation "$label"

    if ! have_cmd flatpak; then
        note_skip "flatpak not found" "$label skipped: flatpak not found"
        return 3
    fi

    before=$(paths_size /var/lib/flatpak "$data_home/flatpak")
    log_info "Detected Flatpak installs (system + user): $(format_size "$before")"

    # Preview every installation execution may modify, separately and
    # without modifying anything: Flatpak has no true dry-run for
    # --unused, but running it per-installation with stdin from /dev/null
    # makes it list that installation's unused refs, reach its prompt,
    # read EOF (answered "n"), and abort without removing anything
    # (verified against a real isolated install). A single combined
    # invocation cannot be relied on here: its preview stops at the
    # first installation's prompt, so the other installation's targets
    # would never be shown. Execution below re-runs --unused per
    # previewed installation only, after confirmation.
    local -a unused_installs=()
    local inst
    for inst in system user; do
        out=$(flatpak uninstall --unused --"$inst" </dev/null 2>&1)
        preview_rc=$?
        show_output_verbose "$out"
        if [[ "$out" == *"Nothing unused"* ]]; then
            log_info "$label: nothing unused in the $inst installation"
            continue
        fi
        if [[ -z "$out" ]]; then
            note_fail "could not preview unused refs ($inst, exit $preview_rc)" "$label failed: preview query for $inst installation exited $preview_rc with no output"
            return 1
        fi
        unused_installs+=("$inst")
        log_info "Unused refs preview ($inst installation):"
        while IFS= read -r line; do
            [[ "$line" == *"Proceed with these changes"* ]] && continue
            [[ -n "$line" ]] && log_info "  $line"
        done <<<"$out"
    done

    if [[ "${#unused_installs[@]}" -eq 0 ]]; then
        note_skip "nothing unused" "$label skipped: nothing unused to remove"
        return 3
    fi

    if [[ "$DRY_RUN" == true ]]; then
        log_warning "Flatpak has no true dry-run; the lists above are no-change previews (EOF at each prompt). Nothing was removed."
        for inst in "${unused_installs[@]}"; do
            log_info "[DRY RUN] Would execute after confirmation: flatpak uninstall --unused --$inst --assumeyes --noninteractive"
        done
        return 0
    fi

    if [[ "$AUTO_YES" == true ]]; then
        # Explicit --yes is the confirmation for this module (the preview
        # above was still shown).
        :
    else
        if ! require_confirmation_after_preview "Remove the unused Flatpak runtimes listed above?"; then
            note_skip "not confirmed" "$label skipped: not confirmed (declined or EOF)"
            return 3
        fi
    fi

    rc=0
    for inst in "${unused_installs[@]}"; do
        show_command_verbose flatpak uninstall --unused --"$inst" --assumeyes --noninteractive
        out=$(flatpak uninstall --unused --"$inst" --assumeyes --noninteractive 2>&1)
        inst_rc=$?
        [[ "$inst_rc" -ne 0 ]] && rc=1
        show_output_verbose "$out"
    done

    after=$(paths_size /var/lib/flatpak "$data_home/flatpak")
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"

    if [[ "$rc" -eq 0 ]]; then
        log_success "$label done (measured freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "flatpak uninstall exited $rc" "$label failed (exit $rc; measured freed $(format_size "$freed") so far)"
    return 1
}

clean_snap() {
    local label="Snap disabled revisions"
    local before after freed rc=0 out line name rev
    local -a targets=()

    LAST_FREED=0
    log_operation "$label"

    if ! have_cmd snap; then
        note_skip "snap not found" "$label skipped: snap not found"
        return 3
    fi

    # Query snapd and check its exit status: a failed query is a failure,
    # never indistinguishable from "no disabled revisions".
    local list_out list_rc notes _version _tracking _publisher
    local -a note_parts=()
    list_out=$(snap list --all 2>/dev/null)
    list_rc=$?
    if [[ "$list_rc" -ne 0 ]]; then
        note_fail "snap list exited $list_rc" "$label failed: could not query snap revisions (snap list exit $list_rc)"
        return 1
    fi

    # Identify disabled revisions only: rows of `snap list --all` whose
    # Notes column contains a comma-separated "disabled" token (it may sit
    # alongside others, e.g. "disabled,base"). The active revision's row
    # never carries that token, and removal is by explicit revision.
    local is_disabled part
    while IFS= read -r line; do
        [[ -z "$line" || "$line" == "Name"* ]] && continue
        read -r name _version rev _tracking _publisher notes <<<"$line"
        is_disabled=0
        IFS=',' read -ra note_parts <<<"$notes"
        for part in "${note_parts[@]}"; do
            part="${part//[[:space:]]/}"
            [[ "$part" == "disabled" ]] && is_disabled=1
        done
        [[ "$is_disabled" -eq 1 ]] || continue
        [[ "$name" =~ ^[A-Za-z0-9._-]+$ && "$rev" =~ ^[0-9]+$ ]] || continue
        targets+=("$name:$rev")
    done <<<"$list_out"

    if [[ "${#targets[@]}" -eq 0 ]]; then
        note_skip "no disabled Snap revisions" "$label skipped: no disabled revisions found"
        return 3
    fi

    local t
    log_info "Disabled revisions that would be removed:"
    for t in "${targets[@]}"; do
        log_info "  ${t%%:*} revision ${t##*:}"
    done

    before=$(dir_size /var/lib/snapd/snaps)
    log_warning "Only these disabled revisions are removed; snapshots of snap data remain available via 'snap restore'."

    if [[ "$DRY_RUN" == true ]]; then
        # Estimate from the revision blob files when present.
        local snap_file estimate=0 found=0
        for t in "${targets[@]}"; do
            snap_file="/var/lib/snapd/snaps/${t%%:*}_${t##*:}.snap"
            if [[ -f "$snap_file" ]]; then
                estimate=$((estimate + $(dir_size "$snap_file")))
                found=1
            fi
        done
        if [[ "$found" -eq 1 ]]; then
            LAST_FREED="$estimate"
        else
            ESTIMATE_KNOWN=0
        fi
        for t in "${targets[@]}"; do
            local prefix_text=""
            build_priv_prefix_drycheck && [[ "${#PRIV_PREFIX[@]}" -gt 0 ]] && prefix_text="sudo "
            log_info "[DRY RUN] Would execute: ${prefix_text}snap remove --revision=${t##*:} ${t%%:*}"
        done
        if ! build_priv_prefix_drycheck; then
            note_skip "cannot execute: sudo required but not found" "$label cannot execute: sudo required (as non-root) but not found"
            return 3
        fi
        return 0
    fi

    if ! require_confirmation_after_preview "Remove ${#targets[@]} disabled Snap revision(s) listed above?"; then
        note_skip "not confirmed" "$label skipped: not confirmed"
        return 3
    fi

    if ! build_priv_prefix; then
        note_fail "sudo is required but was not found" "$label failed: sudo required (as non-root) but not found"
        return 1
    fi

    local snap_rc
    for t in "${targets[@]}"; do
        name="${t%%:*}"
        rev="${t##*:}"
        show_command_verbose "${PRIV_PREFIX[@]}" snap remove "--revision=$rev" "$name"
        out=$("${PRIV_PREFIX[@]}" snap remove "--revision=$rev" "$name" 2>&1)
        snap_rc=$?
        show_output_verbose "$out"
        [[ "$snap_rc" -ne 0 ]] && rc=1
    done

    after=$(dir_size /var/lib/snapd/snaps)
    freed=$(clamped_freed "$before" "$after")
    LAST_FREED="$freed"

    if [[ "$rc" -eq 0 ]]; then
        log_success "$label removed (measured freed $(format_size "$freed"))"
        return 0
    fi
    note_fail "at least one snap remove failed" "$label failed (measured freed $(format_size "$freed") so far)"
    return 1
}

#═══════════════════════════════════════════════════════════════════════════════
# SELECTION HELPERS
#═══════════════════════════════════════════════════════════════════════════════

module_index() {
    local key="$1" i
    for i in "${!MODULE_KEYS[@]}"; do
        [[ "${MODULE_KEYS[$i]}" == "$key" ]] && { printf '%s' "$i"; return 0; }
    done
    return 1
}

add_module() {
    local key="$1" existing
    for existing in "${SELECTED[@]}"; do
        [[ "$existing" == "$key" ]] && return 0
    done
    SELECTED+=("$key")
}

add_safe_system_set() {
    add_module pacman
    add_module yay
    add_module journal
    add_module thumbnails
    add_module temp
}

add_dev_set() {
    add_module npm
    add_module pnpm
    add_module bun
    add_module gradle
}

add_apps_set() {
    add_module discord
    add_module browser-cache
}

usage_error() {
    printf '%b[X]%s %s\n' "$RED$BOLD" "$NC" "$1" >&2
    printf 'Try "%s --help" for usage.\n' "$(basename -- "$0")" >&2
    exit 2
}

#═══════════════════════════════════════════════════════════════════════════════
# ARGUMENT PARSING
#═══════════════════════════════════════════════════════════════════════════════

while [[ $# -gt 0 ]]; do
    case "$1" in
        -h|--help)
            print_help
            exit 0
            ;;
        -V|--version)
            printf '%s %s\n' "$APP_NAME" "$APP_VERSION"
            exit 0
            ;;
        -a|--all)
            # Safe default modules only. Deliberately does NOT set AUTO_YES:
            # confirmation-gated modules added explicitly still prompt
            # unless --yes is also supplied.
            add_safe_system_set
            shift
            ;;
        -y|--yes)
            AUTO_YES=true
            shift
            ;;
        -d|--dry-run)
            DRY_RUN=true
            shift
            ;;
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -q|--quiet)
            QUIET=true
            shift
            ;;
        --pacman)
            add_module pacman
            shift
            ;;
        --yay)
            add_module yay
            shift
            ;;
        --journal|--journal=*)
            if [[ "$1" == --journal=* ]]; then
                JOURNAL_SIZE="${1#--journal=}"
            else
                # Bare --journal keeps any previously specified size; the
                # default is applied after parsing when none was given.
                if [[ $# -ge 2 && "$2" != -* ]]; then
                    JOURNAL_SIZE="$2"
                    shift
                fi
            fi
            add_module journal
            shift
            ;;
        --thumbnails)
            add_module thumbnails
            shift
            ;;
        --temp)
            add_module temp
            shift
            ;;
        --trash)
            add_module trash
            shift
            ;;
        --npm)
            add_module npm
            shift
            ;;
        --pnpm)
            add_module pnpm
            shift
            ;;
        --bun)
            add_module bun
            shift
            ;;
        --gradle)
            add_module gradle
            shift
            ;;
        --discord)
            add_module discord
            shift
            ;;
        --browser-cache)
            add_module browser-cache
            shift
            ;;
        --flatpak)
            add_module flatpak
            shift
            ;;
        --snap)
            add_module snap
            shift
            ;;
        --system)
            add_safe_system_set
            shift
            ;;
        --dev)
            add_dev_set
            shift
            ;;
        --apps)
            add_apps_set
            shift
            ;;
        --ram)
            RAM_DEPRECATED=true
            shift
            ;;
        --cache)
            printf '%b[X]%s --cache was removed in v2.0: blanket deletion of ~/.cache can destroy application data.\n' "$RED$BOLD" "$NC" >&2
            printf '%s\n' "Use targeted modules instead: --thumbnails, --npm, --discord, --browser-cache." >&2
            exit 2
            ;;
        *)
            usage_error "Unknown option: $1"
            ;;
    esac
done

# Apply the journal default, then normalize + validate: a K/M/G/T suffix
# is required (bare numbers mean bytes to journalctl and are rejected),
# as are zero and malformed values.
if [[ -z "$JOURNAL_SIZE" ]]; then
    JOURNAL_SIZE="$DEFAULT_JOURNAL_SIZE"
fi
JOURNAL_SIZE=$(printf '%s' "$JOURNAL_SIZE" | tr '[:lower:]' '[:upper:]')
if [[ ! "$JOURNAL_SIZE" =~ ^([0-9]+)[KMGT]$ ]] || [[ $((10#${BASH_REMATCH[1]})) -eq 0 ]]; then
    usage_error "Invalid journal size: --journal requires a non-zero size with K/M/G/T suffix, e.g. 200M or 1G"
fi

# --quiet takes precedence over --verbose (documented in --help).
if [[ "$QUIET" == true ]]; then
    VERBOSE=false
fi

#═══════════════════════════════════════════════════════════════════════════════
# MODE RESOLUTION
#═══════════════════════════════════════════════════════════════════════════════

print_header

# HOME must be absolute and used XDG variables absolute (invalid relative
# XDG values are ignored in favour of HOME-based defaults). Runs after
# parsing so --help/--version work in a broken environment.
validate_runtime_paths

if [[ "${#SELECTED[@]}" -eq 0 && "$RAM_DEPRECATED" == false ]]; then
    if [[ "$DRY_RUN" == true ]]; then
        log_info "No modules selected; previewing the safe default set (same as --all --dry-run)."
        add_safe_system_set
    elif [[ -t 0 ]]; then
        INTERACTIVE_MODE=true
        printf '%bInteractive mode:%s answer y/N per operation. Nothing runs without your yes.\n\n' "$BOLD" "$NC"
        idx=0
        while [[ "$idx" -lt "${#MODULE_KEYS[@]}" ]]; do
            key="${MODULE_KEYS[$idx]}"
            prompt_text="${MODULE_PROMPTS[$idx]}"
            if [[ "$idx" -eq 2 ]]; then
                prompt_text="Vacuum systemd journal logs to $JOURNAL_SIZE?"
            fi
            if [[ "$AUTO_YES" == true ]]; then
                # --yes auto-accepts interactive selection prompts; all
                # downstream safety gates (active processes, path
                # validation, previews) still apply.
                add_module "$key"
            else
                printf '%b[?]%s %s %b(y/N)%s: ' "$YELLOW$BOLD" "$NC" "$prompt_text" "$DIM" "$NC"
                reply=""
                if IFS= read -r reply && [[ "$reply" =~ ^[Yy]([Ee][Ss])?$ ]]; then
                    add_module "$key"
                else
                    SKIPPED_LIST+=("${MODULE_LABELS[$idx]} (declined)")
                fi
            fi
            idx=$((idx + 1))
        done
        printf '\n'
    else
        printf '%b[X]%s No cleanup operations selected and stdin is not a terminal, so interactive mode is unavailable.\n' "$RED$BOLD" "$NC" >&2
        printf '%s\n' "Select a module (e.g. --all, --system, --pacman) or re-run in a terminal. Use --help for usage." >&2
        exit 2
    fi
fi

if [[ "$DRY_RUN" == true && "$QUIET" == false ]]; then
    printf '%b╔══════════════════════════════════════════════════╗%s\n' "$YELLOW$BOLD" "$NC"
    printf '%b║          DRY RUN MODE - NO CHANGES MADE          ║%s\n' "$YELLOW$BOLD" "$NC"
    printf '%b╚══════════════════════════════════════════════════╝%s\n\n' "$YELLOW$BOLD" "$NC"
fi

if [[ "$VERBOSE" == true ]]; then
    log_info "Verbose mode enabled"
fi
if [[ "$AUTO_YES" == true ]]; then
    log_info "Auto-yes mode enabled"
fi

if [[ "$RAM_DEPRECATED" == true ]]; then
    log_warning "--ram is deprecated in v2.0: dropping kernel RAM caches does not reclaim disk space and does not persist. It is a no-op here; use disk-space modules instead."
    SKIPPED_LIST+=("RAM cache (deprecated no-op)")
fi

if [[ "${#SELECTED[@]}" -gt 0 && "$QUIET" == false ]]; then
    printf '%bSelected operations:%s\n' "$BOLD" "$NC"
    for key in "${SELECTED[@]}"; do
        idx=$(module_index "$key")
        printf '  - %s\n' "${MODULE_LABELS[$idx]}"
    done
    print_divider
    printf '\n'
fi

#═══════════════════════════════════════════════════════════════════════════════
# EXECUTION (canonical order, deduplicated by add_module)
#═══════════════════════════════════════════════════════════════════════════════

for key in "${SELECTED[@]}"; do
    idx=$(module_index "$key")
    label="${MODULE_LABELS[$idx]}"

    LAST_FREED=0
    LAST_SKIP_REASON=""
    LAST_FAIL_REASON=""
    ESTIMATE_KNOWN=1
    # Direct dispatch: each cleaner is named literally here, keeping the
    # call graph statically visible (no indirect "$func_name" dispatch).
    rc=1
    case "$key" in
        pacman) clean_pacman; rc=$? ;;
        yay) clean_yay; rc=$? ;;
        journal) clean_journal; rc=$? ;;
        thumbnails) clean_thumbnails; rc=$? ;;
        temp) clean_temp; rc=$? ;;
        trash) clean_trash; rc=$? ;;
        npm) clean_npm; rc=$? ;;
        pnpm) clean_pnpm; rc=$? ;;
        bun) clean_bun; rc=$? ;;
        gradle) clean_gradle; rc=$? ;;
        discord) clean_discord; rc=$? ;;
        browser-cache) clean_browser_cache; rc=$? ;;
        flatpak) clean_flatpak; rc=$? ;;
        snap) clean_snap; rc=$? ;;
        *) log_error "Unknown module: $key" ;;
    esac
    if [[ "$DRY_RUN" == true && "$rc" -eq 0 && "$ESTIMATE_KNOWN" -eq 0 ]]; then
        DRY_ESTIMATE_INCOMPLETE=true
    fi

    # Actual measured gain counts even when that operation ultimately failed.
    [[ "$LAST_FREED" =~ ^[0-9]+$ ]] || LAST_FREED=0
    TOTAL_FREED=$((TOTAL_FREED + LAST_FREED))

    case "$rc" in
        0)
            SUCCESS_LIST+=("$label")
            ;;
        3)
            if [[ -n "$LAST_SKIP_REASON" ]]; then
                SKIPPED_LIST+=("$label ($LAST_SKIP_REASON)")
            else
                SKIPPED_LIST+=("$label")
            fi
            ;;
        *)
            if [[ -n "$LAST_FAIL_REASON" ]]; then
                FAILED_LIST+=("$label ($LAST_FAIL_REASON)")
            else
                FAILED_LIST+=("$label")
            fi
            ;;
    esac
    print_divider
done

#═══════════════════════════════════════════════════════════════════════════════
# SUMMARY
#═══════════════════════════════════════════════════════════════════════════════

END_TIME=$(date +%s)
RUNTIME=$((END_TIME - START_TIME))

printf '\n'
if [[ "$DRY_RUN" == true ]]; then
    printf '%bDRY-RUN SUMMARY (no changes made)%s\n' "$CYAN$BOLD" "$NC"
    printf '  Would run:       %s\n' "${#SUCCESS_LIST[@]}"
    printf '  Estimated total: %s (measurable targets only — estimates)\n' "$(format_size "$TOTAL_FREED")"
    if [[ "$DRY_ESTIMATE_INCOMPLETE" == true ]]; then
        printf '  Note:            some operations have no measurable dry-run estimate and are excluded above\n'
    fi
else
    printf '%bOPERATION SUMMARY%s\n' "$CYAN$BOLD" "$NC"
    printf '  Succeeded:       %s\n' "${#SUCCESS_LIST[@]}"
    printf '  Total Space Freed: %s\n' "$(format_size "$TOTAL_FREED")"
fi
printf '  Skipped:         %s\n' "${#SKIPPED_LIST[@]}"
printf '  Failed:          %s\n' "${#FAILED_LIST[@]}"
printf '  Execution Time:  %ss\n' "$RUNTIME"

if [[ "${#SUCCESS_LIST[@]}" -gt 0 ]]; then
    printf '\n%bSucceeded / would run:%s\n' "$GREEN$BOLD" "$NC"
    for item in "${SUCCESS_LIST[@]}"; do
        printf '  [OK]   %s\n' "$item"
    done
fi
if [[ "${#SKIPPED_LIST[@]}" -gt 0 ]]; then
    printf '\n%bSkipped:%s\n' "$YELLOW$BOLD" "$NC"
    for item in "${SKIPPED_LIST[@]}"; do
        printf '  [SKIP] %s\n' "$item"
    done
fi
if [[ "${#FAILED_LIST[@]}" -gt 0 ]]; then
    printf '\n%bFailed:%s\n' "$RED$BOLD" "$NC"
    for item in "${FAILED_LIST[@]}"; do
        printf '  [FAIL] %s\n' "$item"
    done
fi

printf '\n'
if [[ "$DRY_RUN" == true ]]; then
    printf '%bDry run complete - no changes were made. Re-run without --dry-run to execute.%s\n' "$CYAN$BOLD" "$NC"
elif [[ "${#FAILED_LIST[@]}" -gt 0 ]]; then
    printf '%bCleanup finished with failures - see above.%s\n' "$YELLOW$BOLD" "$NC"
else
    printf '%b%s — Cleanup Complete - Stay Secure%s\n' "$GREEN$BOLD" "$APP_NAME" "$NC"
fi
printf '\n'

if [[ "${#FAILED_LIST[@]}" -gt 0 ]]; then
    exit 1
fi
exit 0
