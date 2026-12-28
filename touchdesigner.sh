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
echo "Install TouchDesigner with: touchdesigner install" >&2
exit 1
