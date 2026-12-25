#!/usr/bin/env bash
# arch-sdcard-updater — space-aware incremental updater for Arch on SD cards
# Runs one full upgrade when it fits. When it doesn't, updates in the smallest steps
# that leave every installed program with the libraries it needs.

set -euo pipefail

# ── Argument parsing ────────────────────────────────────────────────────────────────────────────────

SKIP_HEAVY=false
OVERNIGHT_MODE=false
NO_PROTECTION=false
for arg in "$@"; do
    case "$arg" in
        --skip-heavy) SKIP_HEAVY=true ;;
        --overnight-mode) OVERNIGHT_MODE=true ;;
        --no-protection) NO_PROTECTION=true ;;
        *) echo "Unknown argument: $arg"; exit 1 ;;
    esac
done

# ── Config file ───────────────────────────────────────────────────────────────

CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/arch-sdcard-updater"
CONFIG_FILE="$CONFIG_DIR/config"

if [[ ! -f "$CONFIG_FILE" ]]; then
    mkdir -p "$CONFIG_DIR"
    cat > "$CONFIG_FILE" << 'EOF'
# arch-sdcard-updater configuration
# All changes take effect on next run.

# Stop updating when free space drops below this (MB)
SPACE_THRESHOLD_MB=200

# Survival mode: if free_space < smallest_package * SURVIVAL_MARGIN,
# switch to largest-first sort to maximize space recovered per install.
# Otherwise smallest-first to maximize number of packages updated.
SURVIVAL_MARGIN=2

# Timeout for downloads from the repos (minutes per package). Installing is never cut off:
# a pacman killed halfway leaves the system half-updated.
TIMEOUT_REPO_MIN=5

# Timeout for AUR package builds (minutes). AUR packages may compile from
# source. webkit2gtk, chromium etc. can take 1-2h on slow hardware.
TIMEOUT_AUR_MIN=120

# Skip AUR packages with installed size above this (MB). --skip-heavy flag.
HEAVY_THRESHOLD_MB=500
EOF
    echo "==> Config created at $CONFIG_FILE — edit to customize."
fi

# shellcheck source=/dev/null
source "$CONFIG_FILE"

# ── Backfill missing config keys ─────────────────────────────────────────────────────

if [[ -z "${HEAVY_THRESHOLD_MB+_}" ]]; then
    printf '\n# Skip heavy AUR packages with --skip-heavy\nHEAVY_THRESHOLD_MB=500\n' >> "$CONFIG_FILE"
    HEAVY_THRESHOLD_MB=500
fi

# ── SSH + tmux guard ──────────────────────────────────────────────────────────────

if [[ -n "${SSH_CONNECTION:-}" ]] && [[ -z "${TMUX:-}" ]] && [[ -z "${STY:-}" ]]; then
    if command -v tmux &>/dev/null; then
        echo "==> SSH session detected without tmux."
        echo "    Relaunching inside tmux session 'sdupdate'..."
        echo "    If disconnected, reconnect and run: tmux attach -t sdupdate"
        echo "    Caching sudo credentials..."
        sudo -v
        tmux new-session -d -s sdupdate "$0" "$@" 2>/dev/null || true
        echo "    Attached. If disconnected, run: tmux attach -t sdupdate"
        exec tmux attach -t sdupdate
    else
        echo "==> WARNING: SSH without tmux. Install for resilience: sudo pacman -S tmux"
        echo "==> Continuing unprotected..."
    fi
fi

# ── tmux session pause ──────────────────────────────────────────────────────────────


tmux_pause() {
    if [[ -n "${TMUX:-}" ]]; then
        echo ""
        read -rp "==> Press Enter to close tmux session..."
    fi
}
tmux_error() {
    echo ""
    echo "==> CRASH at line $1: $2"
    tmux_pause
}
trap 'tmux_error $LINENO "$BASH_COMMAND"' ERR
cleanup() { rm -rf -- "${GUARD_DIR:-/nonexistent}" "${OUTPUT_CAP:-/nonexistent}"; tmux_pause; }
trap cleanup EXIT

# ── Logging setup ─────────────────────────────────────────────────────────────

LOG_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/arch-sdcard-updater"
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
LOG_SUCCESS="$LOG_DIR/success-$TIMESTAMP.log"
LOG_SKIP="$LOG_DIR/skip-$TIMESTAMP.log"
LOG_FAIL="$LOG_DIR/fail-$TIMESTAMP.log"
LOG_ORPHAN="$LOG_DIR/orphaned.log"

mkdir -p "$LOG_DIR"

# Per-invocation output capture. pacman aborts a conflicted transaction before
# it starts, so /var/log/pacman.log only ever gets the "[PACMAN] Running ..."
# line — never the conflict text. That text is split across both streams:
#   stderr: error: failed to prepare transaction (could not satisfy dependencies)
#   stdout: :: installing systemd-libs (261.1-1) breaks dependency '...' required by systemd
# The blocker names are only on stdout, so both streams must be captured.
# Scoping to one invocation also keeps a conflict from one package from
# leaking into the verdict for every package after it.
OUTPUT_CAP="$LOG_DIR/.output-$$"
: > "$OUTPUT_CAP"

# Packages already installed as part of another package's step; skipped when reached in queue
declare -A GROUP_DONE=()

# Packages held back this run because their step does not fit on the disk
declare -A HELD=()

# Packages that timed out — tracked for end-of-run advice
TIMED_OUT_PKGS=()
TIMED_OUT_TYPES=()

# ── Priority tiers ────────────────────────────────────────────────────────────

TIER1=(pacman glibc systemd systemd-libs filesystem)
TIER2=(linux linux-lts linux-zen linux-hardened mkinitcpio openssl gcc-libs libgcc)

# ── Helpers ───────────────────────────────────────────────────────────────────

log_success() { echo "$1" | tee -a "$LOG_SUCCESS"; }
log_skip()    { echo "$1" | tee -a "$LOG_SKIP";    }
log_fail()    { echo "$1" | tee -a "$LOG_FAIL";    }
log_orphan()  {
    if ! grep -qxF "$1" "$LOG_ORPHAN" 2>/dev/null; then
        echo "$1" >> "$LOG_ORPHAN"
    fi
}

count_lines() { [[ -f "$1" ]] && wc -l < "$1" || echo 0; }

free_mb() { df --output=avail -m / | tail -1 | tr -d ' '; }

check_space() {
    local free
    free=$(free_mb)
    if (( free < SPACE_THRESHOLD_MB )); then
        echo ""
        echo "==> STOPPING: free space ${free}MB below threshold ${SPACE_THRESHOLD_MB}MB"
        show_orphan_summary
        show_timeout_summary
        echo "==> Logs: $LOG_DIR"
        exit 0
    fi
}

is_orphan() { ! pacman -Si "$1" &>/dev/null && ! yay -Si "$1" &>/dev/null; }
is_aur()    { ! pacman -Si "$1" &>/dev/null; }

# ── Conflict parsing ──────────────────────────────────────────────────────────

CONFLICT_PATTERN='could not satisfy dependencies|breaks dependency|conflicting dependencies|are in conflict'

# Pull the blocking package names out of captured pacman output. Handles the
# three shapes pacman emits when a version-locked group is updated piecemeal:
#   :: installing gstreamer (1.26.0-1) breaks dependency 'gstreamer=1.24.10' required by gst-plugins-base-libs
#   :: removing x265 breaks dependency 'libx265.so' required by ffmpeg
#   :: gstreamer and gstreamer-git are in conflict
parse_conflict_blockers() {
    local f="$1"
    {
        sed -nE "s/.*required by ([A-Za-z0-9@._+-]+).*/\1/p"                     "$f"
        sed -nE "s/.*removing ([A-Za-z0-9@._+-]+) breaks dependency.*/\1/p"      "$f"
        sed -nE "s/.*installing ([A-Za-z0-9@._+-]+) .*breaks dependency.*/\1/p"  "$f"
        sed -nE "s/.*:: ([A-Za-z0-9@._+-]+) and ([A-Za-z0-9@._+-]+) are in conflict.*/\1\n\2/p" "$f"
    } | sed '/^$/d' | sort -u
}

# ── Timed AUR installer ───────────────────────────────────────────────────────────

run_with_timeout() {
    local pkg="$1"
    local timeout_min="$2"
    local timeout_sec=$(( timeout_min * 60 ))
    if [[ "$NO_PROTECTION" == "true" ]]; then
        nice -n 19 yay -S --noconfirm --needed \
            --answerdiff=None --answerclean=None \
            --removemake --cleanafter \
            "$pkg" &
    else
        local jobs mem_max
        if [[ "$OVERNIGHT_MODE" == "true" ]]; then
            jobs=$(( $(nproc) / 4 ))
            mem_max="25%"
            cpu_quota="25%"
        else
            jobs=$(( $(nproc) / 2 ))
            mem_max="50%"
            cpu_quota="50%"
        fi
        [[ $jobs -lt 1 ]] && jobs=1
        export MAKEFLAGS="-j${jobs}"
        if command -v systemd-run &>/dev/null; then
            nice -n 19 systemd-run --user --scope \
                -p MemoryMax=${mem_max} \
                -p CPUQuota=${cpu_quota} \
                -- \
                yay -S --noconfirm --needed \
                --answerdiff=None --answerclean=None \
                --removemake --cleanafter \
                "$pkg" &
        else
            nice -n 19 yay -S --noconfirm --needed \
                --answerdiff=None --answerclean=None \
                --removemake --cleanafter \
                "$pkg" &
        fi
    fi

    local child_pid=$!
    local elapsed=0

    while kill -0 "$child_pid" 2>/dev/null; do
        sleep 10
        elapsed=$(( elapsed + 10 ))
        if (( elapsed >= timeout_sec )); then
            echo ""
            echo "    TIMEOUT: $pkg exceeded ${timeout_min}min — killing"
            kill "$child_pid" 2>/dev/null
            wait "$child_pid" 2>/dev/null || true
            return 2
        fi
    done

    wait "$child_pid"
}

# ── Group assembly ────────────────────────────────────────────────────────────

# The blockers named in a single conflict report are not always the whole lock
# set. qemu-system-x86 pins both qemu-common and qemu-system-x86-firmware, but
# the firmware's report named only qemu-system-x86 — so a group built from that
# one report still broke the qemu-common pin and failed. Each failed attempt
# names more of the set, so expansion is iterative: bounded, and monotonic
# (the group only grows; if an attempt names nothing new, an identical retry
# would fail identically, so stop).

declare -a GROUP=()
declare -A GROUP_SET=()
GROUP_ADDED=0

group_reset() {
    GROUP=("$1")
    unset GROUP_SET
    declare -gA GROUP_SET=()
    GROUP_SET["$1"]=1
}

# Add repo-only blockers named in $OUTPUT_CAP that are not already in the group.
# Sets GROUP_ADDED. Never call this in a command substitution — the subshell
# would discard the array mutations and the group would silently never grow.
group_add_blockers() {
    GROUP_ADDED=0
    local b
    while IFS= read -r b; do
        [[ -z "$b" ]] && continue
        [[ -n "${GROUP_SET[$b]+_}" ]] && continue
        pacman -Si "$b" &>/dev/null || continue   # repo-only
        GROUP+=("$b")
        GROUP_SET["$b"]=1
        GROUP_ADDED=$(( GROUP_ADDED + 1 ))
    done < <(parse_conflict_blockers "$OUTPUT_CAP")
}

# ── Library guard ─────────────────────────────────────────────────────────────

# pacman only knows the dependencies that packages declare. Many say "openssl", not
# "libssl.so=3-64", so pacman will swap a library while installed programs still need
# the old one, or install a program built for a library that is not there yet. Either
# can take out sudo, pacman or the boot image. So the files themselves are read: what
# each one provides (sonames and symbol versions) and what it needs.

GUARD_DIR="$LOG_DIR/.guard-$$"
INDEX="$GUARD_DIR/installed"
FACTS="$GUARD_DIR/incoming"
declare -A FACTS_READ=()
declare -A FETCHED=()
declare -A GUARD_WARNED=()

# stdin: "package<TAB>file". stdout: "package<TAB>N or P<TAB>bits name[:version]"
library_facts() {
    local list="$GUARD_DIR/list"
    grep -vE '/(modules|firmware|share|include|python[0-9.]*/site-packages/.*\.pyc?)(/|$)' \
        | grep -E '/s?bin/[^/]+$|\.so(\.[^/]*)?$|/lib(32|64|exec)?/.*/[^/.]+$' > "$list" || true
    awk -F'\t' '$2 ~ /\.so(\.[^\/]*)?$/ {n=$2; sub(/.*\//,"",n); print $1 "\tP\t" ($2 ~ /\/lib32\// ? 32 : 64) " " n}' "$list"
    cut -f2 "$list" | tr '\n' '\0' | { sudo xargs -0 -r readelf -hdVW /dev/null 2>/dev/null || true; } | awk -F'\t' '
        FILENAME != "-" {owner[$2]=$1; next}
        /^File: /              {f=substr($0,7); p=owner[f]; so=f; sub(/.*\//,"",so); part=""; next}
        p == ""                {next}
        /^  Class:/            {bits=($0 ~ /ELF32/) ? 32 : 64; next}
        /\(SONAME\)/           {so=$0; sub(/.*\[/,"",so); sub(/\].*/,"",so); print p "\tP\t" bits " " so; next}
        /\(NEEDED\)/           {n=$0; sub(/.*\[/,"",n); sub(/\].*/,"",n); print p "\tN\t" bits " " n; next}
        /^Version symbols/     {part=""; next}
        /^Version definition/  {part="P"; next}
        /^Version needs/       {part="N"; next}
        part == "P" && /Name: / {n=$0; sub(/.*Name: /,"",n); print p "\tP\t" bits " " so ":" n; next}
        part == "N" && /File: / {lib=$0; sub(/.*File: /,"",lib); sub(/ .*/,"",lib); next}
        part == "N" && /Name: / && !/WEAK/ {n=$0; sub(/.*Name: /,"",n); sub(/ .*/,"",n); print p "\tN\t" bits " " lib ":" n}
    ' "$list" -
}

build_index() {
    mkdir -p "$GUARD_DIR"
    echo "==> Reading which libraries the installed programs need (a few minutes on slow storage)..."
    pacman -Ql | sed 's/ /\t/' | grep -v '/$' | library_facts | sort -u > "$INDEX"
    if [[ ! -s "$INDEX" ]]; then
        echo "==> STOPPING: could not read the installed libraries, so step-by-step updates are not safe."
        exit 1
    fi
}

# Everything pacman would install for these packages: "name<TAB>bytes to download<TAB>location"
step_packages() { pacman -Sp --needed --noconfirm --print-format '%n	%s	%l' "$@" 2>/dev/null | grep $'\t' || true; }

# MB needed to download and install the listed packages, on top of the threshold
step_mb() {
    awk -F'\t' '
        FILENAME == ARGV[1] {old[$2]=$1; next}
        FILENAME == ARGV[2] {if (!($2 in new)) new[$2]=$1; next}
        {down+=$2; grow+=new[$1]-old[$1]}
        END {if (grow<0) grow=0; printf "%d\n", (down+grow)/1048576+1}
    ' <(expac -Q '%m	%n') <(expac -S '%m	%n') -
}

read_incoming() {
    local name bytes url file dir need free
    while IFS=$'\t' read -r name bytes url; do
        file="${url#file://}"
        [[ -n "${FACTS_READ[$file]+_}" ]] && continue
        dir="$GUARD_DIR/unpacked"
        rm -rf "$dir"; mkdir -p "$dir"
        need=$(expac -S '%m' "$name" | head -1); free=$(df --output=avail -B1 "$dir" | tail -1)
        if (( ${need:-0} + SPACE_THRESHOLD_MB * 1048576 > free )); then
            echo "    not enough room to look inside $name"
            return 1
        fi
        bsdtar -xf "$file" -C "$dir" --no-same-owner --exclude 'usr/lib/modules/*' --exclude 'usr/lib/firmware/*' \
            --exclude 'usr/share/*' --exclude 'usr/include/*' --exclude 'boot/*' --exclude 'etc/*' --exclude 'var/*' || return 1
        chmod -R u+rwX "$dir"
        find "$dir" \( -type f -o -type l \) -printf "$name\t%p\n" | library_facts | sort -u >> "$FACTS"
        rm -rf "$dir"
        FACTS_READ["$file"]=1
    done < "$GUARD_DIR/step"
}

# What would be missing after this step, that is not missing already:
#   "old<TAB>package<TAB>library"        an installed package loses a library it needs
#   "new<TAB>provider<TAB>library"       an incoming package needs a newer build of an installed one
step_breaks() {
    awk -F'\t' '
        function stem(x) {sub(/\.so.*/,".so",x); return x}
        FILENAME == ARGV[1] {step[$1]=1; next}
        FILENAME == ARGV[2] {
            if ($2 == "P") {had[$3]=1; from[stem($3)]=from[stem($3)] " " $1; if (!($1 in step)) has[$3]=1}
            else if (!($1 in step)) {n++; who[n]=$1; what[n]=$3}
            next
        }
        !($1 in step) {next}
        $2 == "P" {has[$3]=1; next}
        {m++; what_new[m]=$3}
        END {
            for (i=1; i<=n; i++) if (!(what[i] in has) && (what[i] in had)) print "old\t" who[i] "\t" what[i]
            for (i=1; i<=m; i++) if (!(what_new[i] in has)) {
                k=split(from[stem(what_new[i])], f, " ")
                for (j=1; j<=k; j++) if (!(f[j] in step)) print "new\t" f[j] "\t" what_new[i]
            }
        }' <(cut -f1 "$GUARD_DIR/step") "$INDEX" "$FACTS" | sort -u
}

# Add the packages this step would break to the step. Sets GROUP_ADDED.
group_add_library_users() {
    GROUP_ADDED=0
    local side name lib
    while IFS=$'\t' read -r side name lib; do
        [[ -n "${GROUP_SET[$name]+_}" ]] && continue
        if [[ -n "${UPDATABLE_SET[$name]+_}" ]] && pacman -Si "$name" &>/dev/null; then
            GROUP+=("$name"); GROUP_SET["$name"]=1; GROUP_ADDED=$(( GROUP_ADDED + 1 ))
        elif [[ "$side" == "old" ]] && [[ -z "${GUARD_WARNED[$name]+_}" ]]; then
            GUARD_WARNED["$name"]=1
            echo "    NOTE: $name needs ${lib#* }, which goes away, and the repos have no newer $name. It needs a rebuild."
            log_skip "NEEDS-REBUILD $name (${lib#* })"
        fi
    done < <(step_breaks)
}

# ── Health check ──────────────────────────────────────────────────────────────

# Without these the machine cannot repair itself or start.
read -ra VITAL <<< "${SDUPDATE_VITAL:-/usr/bin/bash /usr/bin/pacman /usr/lib/sudo/sudoers.so /usr/bin/kmod /usr/lib/systemd/systemd}"
BOOT_PATTERN='errors were encountered during the build|No modules were added to the image|command failed to execute correctly'

emergency_stop() {
    echo ""
    echo "━━━ STOPPED: DO NOT REBOOT ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    printf '    %s\n' "$@"
    echo ""
    echo "    Nothing more will be updated. To repair, as root (su - works without sudo):"
    echo "      1. If a library is missing: take it from the old package in /var/cache/pacman/pkg:"
    echo "           tar -xf /var/cache/pacman/pkg/OLD-PACKAGE.pkg.tar.zst -C / --skip-old-files usr/lib"
    echo "      2. pacman -Syu"
    echo "      3. mkinitcpio -P    and check that it ends without errors"
    echo "    Reboot only after all of these succeed."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    log_fail "STOPPED $*"
    trap - ERR
    exit 1
}

health_check() {
    local f missing
    local -a wrong=()
    for f in "${VITAL[@]}"; do
        [[ -e "$f" ]] || continue
        missing=$(ldd "$f" 2>/dev/null | awk '/not found/ {print $1}' | sort -u | xargs)
        [[ -n "$missing" ]] && wrong+=("$f is missing: $missing")
    done
    sudo -V &>/dev/null || wrong+=("sudo does not start")
    grep -qE "$BOOT_PATTERN" "$OUTPUT_CAP" && wrong+=("A step after the install failed; the boot image may be incomplete:" "$(grep -E "$BOOT_PATTERN" "$OUTPUT_CAP" | sort -u | head -3)")
    if (( ${#wrong[@]} > 0 )); then emergency_stop "${wrong[@]}"; fi
}

# ── Repo steps ────────────────────────────────────────────────────────────────

# Run pacman showing and keeping its output
pacman_logged() {
    local rc=0
    sudo "$@" 2>&1 | tee "$OUTPUT_CAP" || rc=${PIPESTATUS[0]}
    return "$rc"
}

forget_downloads() {
    local f
    for f in "${!FETCHED[@]}"; do sudo rm -f -- "$f" "$f.sig"; done
    FETCHED=()
}

hold_step() {
    local p
    for p in "${GROUP[@]}"; do HELD["$p"]=1; done
    echo "    HELD: ${GROUP[*]}"
    echo "    $1"
    log_skip "HELD ${GROUP[*]} ($1)"
    forget_downloads
}

# Update one repo package together with everything that has to move with it.
update_repo() {
    local pkg="$1" rc mb free name bytes url p
    group_reset "$pkg"
    FETCHED=()
    while :; do
        step_packages "${GROUP[@]}" > "$GUARD_DIR/step"
        mb=$(step_mb < "$GUARD_DIR/step"); free=$(free_mb)
        if (( mb + SPACE_THRESHOLD_MB > free )); then
            hold_step "these belong together and need $(( mb + SPACE_THRESHOLD_MB - free ))MB more free space"
            return
        fi
        cp "$GUARD_DIR/step" "$GUARD_DIR/before"
        rc=0; pacman_logged timeout "$(( TIMEOUT_REPO_MIN * 60 * $(wc -l < "$GUARD_DIR/step") + 60 ))" pacman -Sw --noconfirm --needed "${GROUP[@]}" >/dev/null || rc=$?
        if (( rc == 124 )); then
            echo "    TIMEOUT: download took more than ${TIMEOUT_REPO_MIN}min per package"
            log_fail "TIMEOUT [repo] ${GROUP[*]}"
            TIMED_OUT_PKGS+=("${GROUP[*]}"); TIMED_OUT_TYPES+=("repo")
            return
        elif (( rc != 0 )); then
            if grep -qE "$CONFLICT_PATTERN" "$OUTPUT_CAP"; then
                group_add_blockers
                if (( GROUP_ADDED > 0 )); then echo "    version lock: ${GROUP_ADDED} more package(s) have to come along"; continue; fi
                hold_step "version conflict that no repo update solves; see above"
            else
                log_fail "ERR [repo] ${GROUP[*]}"
            fi
            tail -5 "$OUTPUT_CAP" >&2
            return
        fi
        step_packages "${GROUP[@]}" > "$GUARD_DIR/step"
        while IFS=$'\t' read -r name bytes url; do
            if awk -F'\t' -v n="$name" '$1==n && $2>0 {f=1} END {exit !f}' "$GUARD_DIR/before"; then FETCHED["${url#file://}"]=1; fi
        done < "$GUARD_DIR/step"
        if ! read_incoming; then hold_step "could not check their libraries"; return; fi
        group_add_library_users
        if (( GROUP_ADDED > 0 )); then echo "    shared libraries: ${GROUP_ADDED} more package(s) have to come along"; continue; fi
        break
    done

    (( ${#GROUP[@]} > 1 )) && echo "    in one step: ${GROUP[*]}"
    rc=0; pacman_logged pacman -S --noconfirm --needed "${GROUP[@]}" || rc=$?
    health_check
    if (( rc != 0 )); then log_fail "ERR [repo] ${GROUP[*]}"; return; fi
    log_success "OK [repo] ${GROUP[*]}"
    for p in "${GROUP[@]}"; do GROUP_DONE["$p"]=1; done
    # The step is installed: its facts replace the old ones
    { awk -F'\t' 'FILENAME == ARGV[1] {step[$1]=1; next} !($1 in step)' "$GUARD_DIR/step" "$INDEX"
      awk -F'\t' 'FILENAME == ARGV[1] {step[$1]=1; next} ($1 in step)' "$GUARD_DIR/step" "$FACTS"; } | sort -u > "$INDEX.new"
    mv "$INDEX.new" "$INDEX"
}

# The normal, supported way to update Arch. Returns 1 if it does not fit or pacman refuses.
full_upgrade() {
    local mb free rc=0
    pacman -Sup --noconfirm --print-format '%n	%s	%l' 2>/dev/null | grep $'\t' > "$GUARD_DIR/step" || true
    if [[ ! -s "$GUARD_DIR/step" ]]; then return 1; fi
    mb=$(step_mb < "$GUARD_DIR/step"); free=$(free_mb)
    if (( mb + SPACE_THRESHOLD_MB > free )); then
        echo "==> A full upgrade needs ${mb}MB plus the ${SPACE_THRESHOLD_MB}MB reserve; ${free}MB is free. Updating in small steps."
        return 1
    fi
    echo "==> There is room (${mb}MB needed, ${free}MB free): one full upgrade."
    pacman_logged pacman -Su --noconfirm || rc=$?
    health_check
    if (( rc != 0 )); then echo "==> pacman could not do a full upgrade; trying in small steps."; return 1; fi
    log_success "OK [full upgrade] $(wc -l < "$GUARD_DIR/step") package(s)"
}

do_update() {
    local pkg="$1"
    if [[ -n "${GROUP_DONE[$pkg]+_}" ]]; then
        echo ""
        echo "==> Already updated together with another package: $pkg"
        DONE_COUNT=$(( DONE_COUNT + 1 ))
        DONE_BYTES=$(( DONE_BYTES + ${QUEUE_SIZES[$pkg]:-0} ))
        print_progress
        return
    fi
    if [[ -n "${HELD[$pkg]+_}" ]]; then
        DONE_COUNT=$(( DONE_COUNT + 1 ))
        DONE_BYTES=$(( DONE_BYTES + ${QUEUE_SIZES[$pkg]:-0} ))
        return
    fi
    echo ""
    echo "==> [$( free_mb )MB free] Updating: $pkg"
    check_space

    if is_orphan "$pkg"; then
        echo "    ORPHAN: $pkg not found in repos or AUR — skipping"
        log_orphan "$pkg"
        DONE_COUNT=$(( DONE_COUNT + 1 ))
        DONE_BYTES=$(( DONE_BYTES + ${QUEUE_SIZES[$pkg]:-0} ))
        print_progress
        return
    fi

    if ! is_aur "$pkg"; then
        update_repo "$pkg"
    elif (( ${#HELD[@]} > 0 )); then
        # An AUR build pulls its dependencies from the repos, past the library guard
        echo "    WAITING: AUR packages come after the held repo packages"
        log_skip "WAITING [AUR] $pkg"
    else
        local rc heavy="false"
        (( ${QUEUE_SIZES[$pkg]:-0} > HEAVY_THRESHOLD_MB * 1024 * 1024 )) && heavy="true"
        [[ "$heavy" == "true" ]] && echo "    HEAVY: running at nice -n 19"
        run_with_timeout "$pkg" "$TIMEOUT_AUR_MIN" && rc=$? || rc=$?
        if [[ $rc -eq 2 ]]; then
            log_fail "TIMEOUT [AUR] $pkg"
            TIMED_OUT_PKGS+=("$pkg")
            TIMED_OUT_TYPES+=("AUR")
        elif [[ $rc -eq 0 ]]; then
            log_success "OK [AUR] $pkg"
        else
            log_fail "ERR [AUR] $pkg"
        fi
    fi
    DONE_COUNT=$(( DONE_COUNT + 1 ))
    DONE_BYTES=$(( DONE_BYTES + ${QUEUE_SIZES[$pkg]:-0} ))
    print_progress
}

# ── Progress bar ─────────────────────────────────────────────────────────────

print_progress() {
    local pct=0
    if (( TOTAL_BYTES > 0 )); then
        pct=$(( DONE_BYTES * 100 / TOTAL_BYTES ))
    elif (( TOTAL_COUNT > 0 )); then
        pct=$(( DONE_COUNT * 100 / TOTAL_COUNT ))
    fi
    local filled=$(( pct * 20 / 100 ))
    local empty=$(( 20 - filled ))
    local bar="" i
    for (( i=0; i<filled; i++ )); do bar+="█"; done
    for (( i=0; i<empty; i++ )); do bar+="░"; done
    local done_mb=$(( DONE_BYTES / 1024 / 1024 ))
    local total_mb=$(( TOTAL_BYTES / 1024 / 1024 ))
    local host="${HOSTNAME:-$(uname -n)}"
    echo ""
    echo "==> Progress: [${bar}] ${pct}% (${DONE_COUNT}/${TOTAL_COUNT} pkgs · ${done_mb}MB / ${total_mb}MB)"
    if [[ -n "${TMUX:-}" ]]; then
        echo "    ${host}  ·  Detach: Ctrl+B, D  ·  Reattach: tmux attach -t sdupdate"
    fi
}

# ── Orphan summary ────────────────────────────────────────────────────────────

show_orphan_summary() {
    if [[ ! -f "$LOG_ORPHAN" ]] || [[ ! -s "$LOG_ORPHAN" ]]; then return; fi

    declare -a SAFE=()
    declare -a BLOCKED=()

    while IFS= read -r pkg; do
        local required_by
        required_by=$(pacman -Qi "$pkg" 2>/dev/null | awk '/^Required By/{for(i=3;i<=NF;i++) printf "%s ", $i; print ""}' | xargs)
        if [[ "$required_by" == "None" ]] || [[ -z "$required_by" ]]; then
            SAFE+=("$pkg")
        else
            BLOCKED+=("$pkg : required by $required_by")
        fi
    done < "$LOG_ORPHAN"

    echo ""
    echo "━━━ Orphaned packages ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if [[ ${#SAFE[@]} -gt 0 ]]; then
        echo "    Removing safe orphans (no dependents)..."
        for pkg in "${SAFE[@]}"; do
            echo "      removing $pkg"
            if sudo pacman -Rns --noconfirm "$pkg" 2>&1; then
                sed -i "/^${pkg}$/d" "$LOG_ORPHAN"
            else
                echo "      WARNING: could not remove $pkg — left in orphan list"
            fi
        done
    fi

    if [[ ${#BLOCKED[@]} -gt 0 ]]; then
        echo ""
        echo "    Blocked orphans (still required by other packages):"
        echo "    Update or remove their dependents first, then re-run."
        echo ""
        for entry in "${BLOCKED[@]}"; do
            echo "    • $entry"
        done
        echo ""
        echo "    To investigate:          pacman -Qi <package-name>"
        echo "    To force-remove (risky): sudo pacman -Rns <package-name>"
    fi

    [[ -s "$LOG_ORPHAN" ]] || rm -f "$LOG_ORPHAN"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
}

# ── Timeout summary ───────────────────────────────────────────────────────────

show_timeout_summary() {
    if [[ ${#TIMED_OUT_PKGS[@]} -eq 0 ]]; then return; fi

    echo ""
    echo "━━━ Timed-out packages ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "    These packages exceeded their timeout and were skipped."
    echo "    Run them alone when you have time:"
    echo ""
    for i in "${!TIMED_OUT_PKGS[@]}"; do
        local pkg="${TIMED_OUT_PKGS[$i]}"
        local type="${TIMED_OUT_TYPES[$i]}"
        if [[ "$type" == "AUR" ]]; then
            echo "      yay -S $pkg"
        else
            echo "      sdupdate    ($pkg: never update it alone with pacman -S)"
        fi
    done
    echo ""
    echo "    To increase timeout, edit $CONFIG_FILE"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
}

# ── Sync databases ───────────────────────────────────────────────────────────

echo "==> Syncing package databases..."
sudo pacman -Sy --noconfirm

# ── Keyring refresh (only if archlinux-keyring has an update) ────────────────

echo "==> Checking keyring..."
if pacman -Qu archlinux-keyring 2>/dev/null | grep -q archlinux-keyring; then
    echo "==> Keyring update available — refreshing..."
    sudo pacman -S --noconfirm archlinux-keyring
    sudo pacman-key --populate archlinux
else
    echo "==> Keyring up to date — skipping."
fi
mkdir -p "$GUARD_DIR"
FULL_DONE=false
if full_upgrade; then FULL_DONE=true; fi

echo "==> Collecting updatable packages..."
mapfile -t UPDATABLE < <({ pacman -Qu 2>/dev/null | grep -v '\[ignored\]' || true; yay -Qua --aur 2>/dev/null || true; } | awk '{print $1}' | sort -u)

if [[ ${#UPDATABLE[@]} -eq 0 ]]; then
    echo "==> Nothing to update."
    show_orphan_summary
    exit 0
fi
if [[ "$FULL_DONE" == "true" ]]; then echo "==> Repo packages done; the rest comes from the AUR."; fi

echo "==> ${#UPDATABLE[@]} package(s) have updates."

declare -A UPDATABLE_SET
for p in "${UPDATABLE[@]}"; do UPDATABLE_SET["$p"]=1; done

# ── Build queue: repo first (smallest to largest), then AUR (smallest to largest)
# Uses expac local db for sizes — covers both repo and AUR installed packages

UPDATABLE_LIST=" ${!UPDATABLE_SET[@]} "

# Get sizes for all updatable packages
SIZED_DATA=$(expac -Q '%m	%n' 2>/dev/null     | awk -v pkgs="$UPDATABLE_LIST" '{if (index(pkgs, " "$2" ")) print $1, $2}')

# Adaptive sort: survival mode if free space < smallest package * SURVIVAL_MARGIN
smallest_bytes=$(echo "$SIZED_DATA" | awk 'BEGIN{m=99999999999} $1+0>0 && $1+0<m {m=$1+0} END{print m+0}')
free_bytes=$(( $(free_mb) * 1024 * 1024 ))
survival_threshold=$(( smallest_bytes * SURVIVAL_MARGIN ))

if (( smallest_bytes > 0 && free_bytes < survival_threshold )); then
    SORT_FLAG="-rn"
    echo "==> SURVIVAL MODE: free space below ${SURVIVAL_MARGIN}x smallest package — sorting largest-first"
else
    SORT_FLAG="-n"
    echo "==> Coverage mode: sorting smallest-first for maximum package count"
fi

REPO_LEFT=false
for p in "${UPDATABLE[@]}"; do if ! is_aur "$p"; then REPO_LEFT=true; break; fi; done
if [[ "$REPO_LEFT" == "true" ]]; then build_index; fi

declare -a QUEUE=()
declare -A QUEUED=()

# Tier 1 first
for pkg in "${TIER1[@]}"; do
    if [[ -n "${UPDATABLE_SET[$pkg]+_}" ]]; then
        QUEUE+=("$pkg"); QUEUED["$pkg"]=1
    fi
done

# Tier 2 next
for pkg in "${TIER2[@]}"; do
    if [[ -n "${UPDATABLE_SET[$pkg]+_}" ]] && [[ -z "${QUEUED[$pkg]+_}" ]]; then
        QUEUE+=("$pkg"); QUEUED["$pkg"]=1
    fi
done

# Repo packages: smallest first, skip already queued
while IFS= read -r pkg; do
    if [[ -n "${UPDATABLE_SET[$pkg]+_}" ]] && [[ -z "${QUEUED[$pkg]+_}" ]] && pacman -Si "$pkg" &>/dev/null; then
        QUEUE+=("$pkg"); QUEUED["$pkg"]=1
    fi
done < <(echo "$SIZED_DATA" | sort $SORT_FLAG | awk '{print $2}')

# AUR packages: binary first, then source-compiled, each sorted by size
# Detect source vs binary by presence of build() in AUR PKGBUILD
declare -a AUR_BINARY=() AUR_SOURCE=() AUR_BINARY_SIZES=() AUR_SOURCE_SIZES=()
while IFS= read -r line; do
    size=$(awk '{print $1}' <<< "$line")
    pkg=$(awk '{print $2}' <<< "$line")
    if [[ -n "${UPDATABLE_SET[$pkg]+_}" ]] && [[ -z "${QUEUED[$pkg]+_}" ]]; then
        if [[ "$SKIP_HEAVY" == "true" ]] && (( HEAVY_THRESHOLD_MB > 0 )) \
           && (( size > HEAVY_THRESHOLD_MB * 1024 * 1024 )); then
            echo "    SKIP-HEAVY: $pkg ($(( size / 1024 / 1024 ))MB) -- run 'yay -S $pkg' separately"
            log_skip "HEAVY $pkg"
            QUEUED["$pkg"]=1
            continue
        fi
        echo "    Checking $pkg (binary or source?)..."
        has_build=$(curl -sf "https://aur.archlinux.org/cgit/aur.git/plain/PKGBUILD?h=${pkg}" \
            | grep -c "^build()" || true)
        if (( has_build > 0 )); then
            AUR_SOURCE+=("$pkg"); AUR_SOURCE_SIZES+=("$size")
        else
            AUR_BINARY+=("$pkg"); AUR_BINARY_SIZES+=("$size")
        fi
        QUEUED["$pkg"]=1
    fi
done < <(echo "$SIZED_DATA" | sort $SORT_FLAG)

# Binary AUR first (already size-sorted), then source-compiled
for pkg in "${AUR_BINARY[@]}"; do QUEUE+=("$pkg"); done
for pkg in "${AUR_SOURCE[@]}"; do QUEUE+=("$pkg"); done

# ── Progress tracking ────────────────────────────────────────────────────────

declare -A QUEUE_SIZES=()
TOTAL_BYTES=0
for pkg in "${QUEUE[@]}"; do
    sz=$(echo "$SIZED_DATA" | awk -v p="$pkg" '$2==p {print $1; exit}')
    sz=${sz:-0}
    QUEUE_SIZES["$pkg"]=$sz
    TOTAL_BYTES=$(( TOTAL_BYTES + sz ))
done
DONE_BYTES=0
DONE_COUNT=0
TOTAL_COUNT=${#QUEUE[@]}

# ── Run the queue ─────────────────────────────────────────────────────────────

echo ""
echo "==> Update queue (${#QUEUE[@]} packages: repo first, then AUR, smallest-first within each):"
printf '    %s\n' "${QUEUE[@]}"
echo ""

for pkg in "${QUEUE[@]}"; do
    do_update "$pkg"
done

# ── Summary ───────────────────────────────────────────────────────────────────

echo ""
echo "==> Done. Summary:"
echo "    Success : $(count_lines "$LOG_SUCCESS")"
echo "    Skipped : $(count_lines "$LOG_SKIP")"
echo "    Failed  : $(count_lines "$LOG_FAIL")"
echo "    Free now: $( free_mb )MB"
echo "    Logs    : $LOG_DIR"

if (( ${#HELD[@]} > 0 )); then
    echo ""
    echo "==> ${#HELD[@]} package(s) held back; each group has to be updated in one step:"
    grep '^HELD' "$LOG_SKIP" | sed 's/^HELD /      /'
    echo "    Free that much space and run sdupdate again. Until then, don't install or update single packages with pacman -S."
fi
show_orphan_summary
show_timeout_summary
