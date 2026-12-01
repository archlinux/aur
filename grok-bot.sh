#!/usr/bin/env bash
#
# Launcher script for spacex-grok-bot (Grok Bot / Sand)
# Provides native Wayland auto-detection, Fcitx5 text-input-v3 IME support,
# and custom user flags loading.
#

set -e

GROK_BOT_BIN="/opt/Grok Bot/grok-bot"

# Chromium bundles an older fontconfig than Arch Linux; suppress cache version warnings.
export FONTCONFIG_NO_CHECK_CACHE_VERSION=1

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

# 2. Load User Custom Flags (~/.config/grok-bot-flags.conf, fallback ~/.config/sand-flags.conf)
XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-${HOME}/.config}"
FLAGS_FILE=""
if [[ -f "${XDG_CONFIG_HOME}/grok-bot-flags.conf" ]]; then
    FLAGS_FILE="${XDG_CONFIG_HOME}/grok-bot-flags.conf"
elif [[ -f "${XDG_CONFIG_HOME}/sand-flags.conf" ]]; then
    FLAGS_FILE="${XDG_CONFIG_HOME}/sand-flags.conf"
fi

if [[ -n "${FLAGS_FILE}" ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        line="$(echo "$line" | sed 's/#.*//;s/^[[:space:]]*//;s/[[:space:]]*$//')"
        [[ -n "$line" ]] && FLAGS+=("$line")
    done < "${FLAGS_FILE}"
fi

exec "${GROK_BOT_BIN}" "${FLAGS[@]}" "$@"
