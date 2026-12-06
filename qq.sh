#!/usr/bin/env bash
#
# Launcher script for tencent-qq
# Provides native Wayland auto-detection, Fcitx5 text-input-v3 support,
# user flags loading with deduplication/merging, upstream dladdr overflow workaround,
# desktop portal URL forwarding, and a lightweight privacy sandbox using bubblewrap.
#

set -e

QQ_BIN="/opt/QQ/qq"
DLADDR_FIX_SO="/usr/lib/tencent-qq/libqq-dladdr-fix.so"

# 1. Clean up known vulnerable libraries and crash files
if [[ -d "${HOME}/.config/QQ/versions" ]]; then
    find "${HOME}/.config/QQ/versions" -name libssh2.so.1 -type f -exec rm -f {} \; 2>/dev/null || true
fi
rm -rf "${HOME}/.config/QQ/crash_files"/* 2>/dev/null || true

# 2. Load User Custom Flags if available
XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-${HOME}/.config}"
USER_FLAGS=()
if [[ -f "${XDG_CONFIG_HOME}/qq-flags.conf" ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        line="${line%%#*}"
        line="${line#"${line%%[![:space:]]*}"}"
        line="${line%"${line##*[![:space:]]}"}"
        if [[ -n "$line" ]]; then
            USER_FLAGS+=("$line")
        fi
    done < "${XDG_CONFIG_HOME}/qq-flags.conf"
fi

# 3. Environment & Platform Auto-detection (respecting user overrides)
has_ozone_platform=0
user_ozone_platform=""
has_wayland_ime=0
has_text_input_ver=0

scan_user_overrides() {
    local arg
    for arg in "$@"; do
        if [[ "$arg" == "--" ]]; then
            break
        fi
        case "$arg" in
            --ozone-platform=*)
                has_ozone_platform=1
                user_ozone_platform="${arg#--ozone-platform=}"
                ;;
            --ozone-platform-hint=*)
                has_ozone_platform=1
                ;;
            --enable-wayland-ime|--disable-wayland-ime)
                has_wayland_ime=1
                ;;
            --wayland-text-input-version=*)
                has_text_input_ver=1
                ;;
        esac
    done
}

scan_user_overrides "${USER_FLAGS[@]}"
scan_user_overrides "$@"

AUTO_FLAGS=()
if [[ -n "${WAYLAND_DISPLAY:-}" && -S "${XDG_RUNTIME_DIR:-}/${WAYLAND_DISPLAY}" ]]; then
    if (( ! has_ozone_platform )); then
        AUTO_FLAGS+=("--ozone-platform=wayland")
    fi
    if [[ -z "${user_ozone_platform}" || "${user_ozone_platform}" == "wayland" ]]; then
        if (( ! has_wayland_ime )); then
            AUTO_FLAGS+=("--enable-wayland-ime")
        fi
        if (( ! has_text_input_ver )); then
            AUTO_FLAGS+=("--wayland-text-input-version=3")
        fi
    fi
else
    if (( ! has_ozone_platform )); then
        AUTO_FLAGS+=("--ozone-platform=x11")
    fi
fi

# Deduplicate flags and merge repeated --enable-features / --disable-features
QQ_FLAGS=()
TAIL_ARGS=()
ENABLE_FEATURES=()
DISABLE_FEATURES=()
declare -A SEEN_FLAGS=()
declare -A SEEN_ENABLE_FEATURES=()
declare -A SEEN_DISABLE_FEATURES=()

append_features() {
    local mode="$1"
    local csv="$2"
    local item
    local -a parts=()
    IFS=',' read -r -a parts <<< "$csv"
    for item in "${parts[@]}"; do
        if [[ -z "$item" ]]; then
            continue
        fi
        if [[ "$mode" == "enable" ]]; then
            if [[ -z "${SEEN_ENABLE_FEATURES[$item]+x}" ]]; then
                SEEN_ENABLE_FEATURES["$item"]=1
                ENABLE_FEATURES+=("$item")
            fi
        else
            if [[ -z "${SEEN_DISABLE_FEATURES[$item]+x}" ]]; then
                SEEN_DISABLE_FEATURES["$item"]=1
                DISABLE_FEATURES+=("$item")
            fi
        fi
    done
}

add_args() {
    local after_dd=0
    local arg
    for arg in "$@"; do
        if (( after_dd )); then
            TAIL_ARGS+=("$arg")
            continue
        fi
        if [[ "$arg" == "--" ]]; then
            after_dd=1
            TAIL_ARGS+=("$arg")
            continue
        fi
        case "$arg" in
            --enable-features=*)
                append_features "enable" "${arg#--enable-features=}"
                ;;
            --disable-features=*)
                append_features "disable" "${arg#--disable-features=}"
                ;;
            --*)
                if [[ -z "${SEEN_FLAGS[$arg]+x}" ]]; then
                    SEEN_FLAGS["$arg"]=1
                    QQ_FLAGS+=("$arg")
                fi
                ;;
            *)
                QQ_FLAGS+=("$arg")
                ;;
        esac
    done
}

add_args "${AUTO_FLAGS[@]}"
add_args "${USER_FLAGS[@]}"
add_args "$@"

if (( ${#ENABLE_FEATURES[@]} > 0 )); then
    _joined_enable="$(IFS=','; printf '%s' "${ENABLE_FEATURES[*]}")"
    QQ_FLAGS+=("--enable-features=${_joined_enable}")
fi
if (( ${#DISABLE_FEATURES[@]} > 0 )); then
    _joined_disable="$(IFS=','; printf '%s' "${DISABLE_FEATURES[*]}")"
    QQ_FLAGS+=("--disable-features=${_joined_disable}")
fi
if (( ${#TAIL_ARGS[@]} > 0 )); then
    QQ_FLAGS+=("${TAIL_ARGS[@]}")
fi

# 4. Upstream dladdr() 256-byte buffer overflow workaround
# Chromium overwrites argv[0] via setproctitle with the full command line, which
# glibc's dladdr() returns as dli_fname; QQ copies it into a fixed 256-byte stack
# buffer and aborts when >= 256 bytes. Set QQ_DISABLE_DLADDR_FIX=1 to opt out.
QQ_LD_PRELOAD="${LD_PRELOAD:-}"
DLADDR_FIX_ACTIVE=0
if [[ "${QQ_DISABLE_DLADDR_FIX:-0}" != "1" && -r "${DLADDR_FIX_SO}" ]]; then
    DLADDR_FIX_ACTIVE=1
    case ":${QQ_LD_PRELOAD// /:}:" in
        *":${DLADDR_FIX_SO}:"*) ;;
        *) QQ_LD_PRELOAD="${DLADDR_FIX_SO}${QQ_LD_PRELOAD:+:${QQ_LD_PRELOAD}}" ;;
    esac
fi

if (( ! DLADDR_FIX_ACTIVE )); then
    _cmdline_len=${#QQ_BIN}
    for _arg in "${QQ_FLAGS[@]}"; do
        _cmdline_len=$(( _cmdline_len + 1 + ${#_arg} ))
    done
    if (( _cmdline_len >= 256 )); then
        printf 'tencent-qq: warning: command line length (%d bytes) >= 256 without dladdr shim; upstream QQ may abort on startup.\n' \
            "${_cmdline_len}" >&2
    fi
fi

# 5. Privacy Sandbox via Bubblewrap (if installed)
# - Direct host $HOME mapping ensures drag-and-drop file sending & native dialogs work
# - Mask ~/.ssh and ~/.gnupg with empty tmpfs to protect user keys
# - Pass through GPU (/dev/dri) and Audio (/dev/snd) for hardware acceleration and calls
# - Forward web links and files to host browser/apps via XDG Desktop Portal
#   (prevents launching a duplicate browser inside the sandbox and corrupting host browser locks)
if command -v bwrap >/dev/null 2>&1; then
    BWRAP_ARGS=(
        --ro-bind / /
        --dev /dev
        --dev-bind-try /dev/dri /dev/dri
        --dev-bind-try /dev/snd /dev/snd
        --tmpfs /dev/shm
        --proc /proc
        --ro-bind-try /sys /sys
        --tmpfs /tmp
        --bind-try /tmp/.X11-unix /tmp/.X11-unix
        --bind /run /run
        --bind "${HOME}" "${HOME}"
        --tmpfs "${HOME}/.ssh"
        --tmpfs "${HOME}/.gnupg"
        --unshare-pid
    )
    if [[ -n "${QQ_LD_PRELOAD}" ]]; then
        BWRAP_ARGS+=(--setenv LD_PRELOAD "${QQ_LD_PRELOAD}")
    fi
    if [[ -n "${XDG_RUNTIME_DIR:-}" && -d "${XDG_RUNTIME_DIR}" && -w "${XDG_RUNTIME_DIR}" ]] && command -v gdbus >/dev/null 2>&1; then
        PORTAL_OPEN_WRAPPER="${XDG_RUNTIME_DIR}/qq-xdg-open"
        PORTAL_OPEN_TMP="$(mktemp "${XDG_RUNTIME_DIR}/qq-xdg-open.XXXXXX")"
        cat << 'EOF' > "${PORTAL_OPEN_TMP}"
#!/usr/bin/env bash
if [[ -n "${LD_PRELOAD:-}" ]]; then
    _clean_preload=""
    IFS=': ' read -r -a _preload_items <<< "${LD_PRELOAD}"
    for _item in "${_preload_items[@]}"; do
        if [[ -n "${_item}" && "${_item}" != "/usr/lib/tencent-qq/libqq-dladdr-fix.so" ]]; then
            _clean_preload="${_clean_preload:+${_clean_preload}:}${_item}"
        fi
    done
    if [[ -n "${_clean_preload}" ]]; then
        export LD_PRELOAD="${_clean_preload}"
    else
        unset LD_PRELOAD
    fi
fi

target=""
after_dd=0
for arg in "$@"; do
    if (( after_dd )); then
        target="$arg"
        break
    fi
    if [[ "$arg" == "--" ]]; then
        after_dd=1
        continue
    fi
    if [[ "$arg" != -* ]]; then
        target="$arg"
        break
    fi
done

if [[ -n "${target}" ]]; then
    if [[ "${target}" =~ ^www\. ]]; then
        target="http://${target}"
    fi

    if [[ ! -e "${target}" && "${target}" =~ ^[a-zA-Z][a-zA-Z0-9+.-]*: && ! "${target}" =~ ^file: ]]; then
        if gdbus call --session \
            --dest org.freedesktop.portal.Desktop \
            --object-path /org/freedesktop/portal/desktop \
            --method org.freedesktop.portal.OpenURI.OpenURI \
            --timeout 5 \
            "" "${target}" "{}" >/dev/null 2>&1; then
            exit 0
        fi
    else
        if [[ "${target}" =~ ^file:// ]]; then
            file_path="${target#file://}"
            file_path="${file_path#localhost}"
            if [[ ! -e "${file_path}" && "${file_path}" == *%* ]]; then
                decoded_path="${file_path//\\/\\\\}"
                decoded_path="${decoded_path//%/\\x}"
                printf -v decoded_path '%b' "${decoded_path}"
                [[ -e "${decoded_path}" ]] && file_path="${decoded_path}"
            fi
        else
            file_path="${target}"
        fi

        if [[ -d "${file_path}" ]]; then
            if gdbus call --session \
                --dest org.freedesktop.portal.Desktop \
                --object-path /org/freedesktop/portal/desktop \
                --method org.freedesktop.portal.OpenURI.OpenDirectory \
                --timeout 5 \
                "" "3" "{}" 3< "${file_path}" >/dev/null 2>&1; then
                exit 0
            fi
        elif [[ -e "${file_path}" ]]; then
            if gdbus call --session \
                --dest org.freedesktop.portal.Desktop \
                --object-path /org/freedesktop/portal/desktop \
                --method org.freedesktop.portal.OpenURI.OpenFile \
                --timeout 5 \
                "" "3" "{}" 3< "${file_path}" >/dev/null 2>&1; then
                exit 0
            fi
        fi
    fi
fi

if [[ -x /tmp/.qq-xdg-open-real ]]; then
    exec /tmp/.qq-xdg-open-real "$@"
fi
exit 1
EOF
        chmod 755 "${PORTAL_OPEN_TMP}"
        mv -f "${PORTAL_OPEN_TMP}" "${PORTAL_OPEN_WRAPPER}"

        if [[ -e /usr/bin/xdg-open ]]; then
            BWRAP_ARGS+=(
                --ro-bind /usr/bin/xdg-open /tmp/.qq-xdg-open-real
                --ro-bind "${PORTAL_OPEN_WRAPPER}" /usr/bin/xdg-open
            )
        else
            BWRAP_ARGS+=(
                --ro-bind "${PORTAL_OPEN_WRAPPER}" /tmp/.qq-bin/xdg-open
                --setenv PATH "/tmp/.qq-bin:${PATH}"
            )
        fi
    fi
    if [[ -n "${XAUTHORITY:-}" && -f "${XAUTHORITY}" ]]; then
        BWRAP_ARGS+=(--ro-bind-try "${XAUTHORITY}" "${XAUTHORITY}")
    fi
    for dev_node in /dev/video*; do
        if [[ -e "$dev_node" ]]; then
            BWRAP_ARGS+=(--dev-bind "$dev_node" "$dev_node")
        fi
    done

    exec bwrap "${BWRAP_ARGS[@]}" "${QQ_BIN}" "${QQ_FLAGS[@]}"
else
    if [[ -n "${QQ_LD_PRELOAD}" ]]; then
        export LD_PRELOAD="${QQ_LD_PRELOAD}"
    fi
    exec "${QQ_BIN}" "${QQ_FLAGS[@]}"
fi
