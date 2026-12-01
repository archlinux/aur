#!/bin/sh
# SPDX-License-Identifier: 0BSD
set -eu

usage() {
    printf '%s\n' 'Usage: agy-powertools {install|uninstall|--version|--help}' \
        '  install    Register or update the plugin for the current user. Reopen Antigravity afterwards.' \
        '  uninstall  Unregister the plugin and keep its settings. Run before removing the system package.'
}

case "${1-}" in
    ''|-h|--help)
        usage
        exit 0
        ;;
    install|uninstall|--version)
        if [ "$#" -ne 1 ]; then
            usage >&2
            exit 2
        fi
        ;;
    *)
        usage >&2
        exit 2
        ;;
esac

launcher=$(readlink -f -- "$0")
payload="${launcher%/*}/../share/agy-powertools"

if [ "$1" = --version ]; then
    exec /usr/bin/node -p 'require(process.argv[1]).version' "$payload/package.json"
fi

if [ "$(id -u)" -eq 0 ]; then
    printf '%s\n' 'Run this command as the desktop user.' >&2
    exit 1
fi

case "$1" in
    install) exec /usr/bin/node "$payload/scripts/install.mjs" ;;
    uninstall) exec /usr/bin/node "$payload/scripts/uninstall.mjs" --keep-settings ;;
esac
