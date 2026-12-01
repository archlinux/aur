#!/usr/bin/env bash
#
# Launcher script for spacex-grok-build (Grok Build / Cursor)
# Provides native Wayland auto-detection, Fcitx5 text-input-v3 IME support,
# and custom user flags loading.
#

set -e

GROK_BUILD_CLI="/usr/share/cursor/bin/grok-build"

# Chromium bundles an older fontconfig than Arch Linux; suppress cache version warnings.
export FONTCONFIG_NO_CHECK_CACHE_VERSION=1

# Pass through untouched inside remote CLI sessions or for pure CLI subcommands.
if [[ -n "${VSCODE_IPC_HOOK_CLI:-}" ]]; then
    exec "${GROK_BUILD_CLI}" "$@"
fi

case "${1:-}" in
    agent|tunnel|serve-web|status|-v|--version|-h|--help|--list-extensions|--install-extension|--uninstall-extension|--show-versions|--locate-shell-integration-path|--telemetry)
        exec "${GROK_BUILD_CLI}" "$@"
        ;;
esac

FLAGS=()

# 1. Native Wayland & Fcitx5 IME Auto-detection
if [[ -n "${WAYLAND_DISPLAY:-}" && -S "${XDG_RUNTIME_DIR:-}/${WAYLAND_DISPLAY}" ]]; then
    FLAGS+=(
        "--ozone-platform-hint=auto"
        "--enable-wayland-ime"
        "--wayland-text-input-version=3"
        "--enable-features=WaylandWindowDecorations"
    )
fi

# 2. Load User Custom Flags (~/.config/grok-build-flags.conf, fallback ~/.config/cursor-flags.conf)
XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-${HOME}/.config}"
FLAGS_FILE=""
if [[ -f "${XDG_CONFIG_HOME}/grok-build-flags.conf" ]]; then
    FLAGS_FILE="${XDG_CONFIG_HOME}/grok-build-flags.conf"
elif [[ -f "${XDG_CONFIG_HOME}/cursor-flags.conf" ]]; then
    FLAGS_FILE="${XDG_CONFIG_HOME}/cursor-flags.conf"
fi

if [[ -n "${FLAGS_FILE}" ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        line="$(echo "$line" | sed 's/#.*//;s/^[[:space:]]*//;s/[[:space:]]*$//')"
        [[ -n "$line" ]] && FLAGS+=("$line")
    done < "${FLAGS_FILE}"
fi

exec "${GROK_BUILD_CLI}" "${FLAGS[@]}" "$@"
