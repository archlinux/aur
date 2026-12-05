#!/usr/bin/env bash
#
# Launcher script for tencent-qq
# Provides native Wayland auto-detection, Fcitx5 text-input-v3 support,
# user flags loading, desktop portal URL forwarding, and a lightweight privacy sandbox using bubblewrap.
#

set -e

QQ_BIN="/opt/QQ/qq"

# 1. Clean up known vulnerable libraries and crash files
if [[ -d "${HOME}/.config/QQ/versions" ]]; then
    find "${HOME}/.config/QQ/versions" -name libssh2.so.1 -type f -exec rm -f {} \; 2>/dev/null || true
fi
rm -rf "${HOME}/.config/QQ/crash_files"/* 2>/dev/null || true

# 2. Environment & Platform Auto-detection
QQ_FLAGS=()

if [[ -n "${WAYLAND_DISPLAY}" && -S "${XDG_RUNTIME_DIR}/${WAYLAND_DISPLAY}" ]]; then
    QQ_FLAGS+=(
        "--ozone-platform=wayland"
        "--enable-wayland-ime"
        "--wayland-text-input-version=3"
        "--enable-features=UseOzonePlatform"
    )
else
    QQ_FLAGS+=(
        "--ozone-platform=x11"
    )
fi

# 3. Load User Custom Flags if available
XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-${HOME}/.config}"
if [[ -f "${XDG_CONFIG_HOME}/qq-flags.conf" ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        line="$(echo "$line" | sed 's/#.*//;s/^[[:space:]]*//;s/[[:space:]]*$//')"
        [[ -n "$line" ]] && QQ_FLAGS+=("$line")
    done < "${XDG_CONFIG_HOME}/qq-flags.conf"
fi

# 4. Privacy Sandbox via Bubblewrap (if installed)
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
    if [[ -n "${XDG_RUNTIME_DIR}" && -d "${XDG_RUNTIME_DIR}" && -w "${XDG_RUNTIME_DIR}" ]] && command -v gdbus >/dev/null 2>&1; then
        PORTAL_OPEN_WRAPPER="${XDG_RUNTIME_DIR}/qq-xdg-open"
        PORTAL_OPEN_TMP="$(mktemp "${XDG_RUNTIME_DIR}/qq-xdg-open.XXXXXX")"
        cat << 'EOF' > "${PORTAL_OPEN_TMP}"
#!/usr/bin/env bash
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
    if [[ -n "${XAUTHORITY}" && -f "${XAUTHORITY}" ]]; then
        BWRAP_ARGS+=(--ro-bind-try "${XAUTHORITY}" "${XAUTHORITY}")
    fi
    for dev_node in /dev/video*; do
        [[ -e "$dev_node" ]] && BWRAP_ARGS+=(--dev-bind "$dev_node" "$dev_node")
    done

    exec bwrap "${BWRAP_ARGS[@]}" "${QQ_BIN}" "${QQ_FLAGS[@]}" "$@"
else
    exec "${QQ_BIN}" "${QQ_FLAGS[@]}" "$@"
fi
