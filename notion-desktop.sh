#!/bin/sh
# Launcher for Notion Desktop. Extra Electron flags (one per line) can be put in
# ${XDG_CONFIG_HOME:-~/.config}/notion-desktop-flags.conf, e.g. --ozone-platform-hint=auto
flags_file="${XDG_CONFIG_HOME:-$HOME/.config}/notion-desktop-flags.conf"
if [ -r "$flags_file" ]; then
    user_flags=$(grep -v '^[[:space:]]*#' "$flags_file")
fi
# shellcheck disable=SC2086
exec /opt/notion-desktop/Notion $user_flags "$@"
