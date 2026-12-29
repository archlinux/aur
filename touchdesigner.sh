#!/bin/bash
# The `touchdesigner` command of the touchdesigner-linux package.
# Commands go to the packaged installer, the rest to the launcher it wrote in the home.
LAUNCHER="$HOME/.local/bin/launch-touchdesigner.sh"

case "$1" in
    install|update|uninstall|doctor|selftest|dpi|pip|codemeter)
        TD_PROG="touchdesigner" exec /usr/share/touchdesigner-linux/td-install "$@"
        ;;
esac

if [ -x "$LAUNCHER" ]; then
    exec "$LAUNCHER" "$@"
fi

if [ -d "$HOME/.local/share/touchdesigner-linux/prefix/drive_c" ]; then
    echo "TouchDesigner is no longer inside the package. Your license and settings are kept." >&2
fi

# First start: offer the install. Not without a terminal, nor for an option like --version.
if [ -t 0 ] && [ -t 1 ] && [[ "$1" != -* ]]; then
    printf "TouchDesigner is not installed yet. Install it now? (3 GB download) [Y/n] "
    read -r answer || answer=n
    case "$answer" in
        ""|[yY]|[yY][eE][sS])
            TD_PROG="touchdesigner" exec /usr/share/touchdesigner-linux/td-install install
            ;;
    esac
fi

echo "Install TouchDesigner with: touchdesigner install" >&2
exit 1
