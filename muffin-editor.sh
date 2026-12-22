#!/bin/sh
# Muffin's bundled Qt 6.11.1 only ships the xcb platform plugin (Wayland works
# via XWayland). Avoid aborting when QT_QPA_PLATFORM is unset or set to wayland.
case "${QT_QPA_PLATFORM:-}" in
  ""|wayland|wayland-egl|"wayland;xcb")
    export QT_QPA_PLATFORM=xcb
    ;;
esac

# The bundled fontconfig may lack a default system config path.
if [ -z "${FONTCONFIG_FILE:-}" ] && [ -r /etc/fonts/fonts.conf ]; then
  export FONTCONFIG_FILE=/etc/fonts/fonts.conf
fi

exec /opt/muffin-editor/Muffin "$@"
