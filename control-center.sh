#!/bin/bash
# @NAME@ Control Center: always runs with administrator rights. Started by a user it
# asks for the password once (polkit / pkexec) and then runs as root in this desktop
# session; "sudo @ID@-control-center" works too. CC_NO_ROOT=1: run as the user
# (every change then asks for the password).
app=/usr/lib/@ID@/control-center.py
if [ "${1:-}" = --autostart ]; then
    # at login (XDG autostart / session-start): the welcome page, without a password
    # prompt; "Run as administrator" in the window asks for it. Off for a user:
    # untick "Show at login" (~/.config/@ID@-control-center-no-autostart)
    [ "$(id -u)" -eq 0 ] && exit 0
    [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ] || exit 0
    [ -e "${XDG_CONFIG_HOME:-$HOME/.config}/@ID@-control-center-no-autostart" ] && exit 0
    exec 9>"${XDG_RUNTIME_DIR:-/tmp}/@ID@-control-center-autostart.$(id -u).lock"
    flock -n 9 || exit 0                                     # started twice (XDG + session-start)
    sleep "${CC_AUTOSTART_DELAY:-6}"
    pgrep -u "$(id -u)" -f "$app" >/dev/null 2>&1 && exit 0  # already open
    CC_NO_ROOT=1 CC_AUTOSTART=1 exec /usr/bin/python3 "$app" welcome
fi
if [ "$(id -u)" -eq 0 ] || [ "${CC_NO_ROOT:-0}" = 1 ]; then exec /usr/bin/python3 "$app" "$@"; fi
vars=(DISPLAY XAUTHORITY WAYLAND_DISPLAY XDG_RUNTIME_DIR XDG_CURRENT_DESKTOP XDG_SESSION_TYPE XDG_SESSION_DESKTOP
      DESKTOP_SESSION KDE_FULL_SESSION KDE_SESSION_VERSION QT_QPA_PLATFORM QT_QPA_PLATFORMTHEME QT_STYLE_OVERRIDE
      QT_SCALE_FACTOR QT_SCREEN_SCALE_FACTORS QT_AUTO_SCREEN_SCALE_FACTOR QT_ENABLE_HIGHDPI_SCALING QT_FONT_DPI
      GDK_SCALE LANG LANGUAGE LC_ALL LC_MESSAGES DBUS_SESSION_BUS_ADDRESS XCURSOR_THEME XCURSOR_SIZE GTK_THEME)
args=()
for v in "${vars[@]}"; do [ -n "${!v:-}" ] && args+=("$v=${!v}"); done
pkexec /usr/lib/@ID@/cc-root "$(id -un)" "${args[@]}" -- "$@"
rc=$?
[ "${CC_RELAUNCH:-0}" = 1 ] && exit $rc                     # "Run as administrator" in a user window
case $rc in
    126) exit 0 ;;                                          # the password dialog was closed
    127) CC_NO_ROOT=1 exec /usr/bin/python3 "$app" "$@" ;;   # not allowed / no polkit agent
esac
exit $rc
