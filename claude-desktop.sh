#!/bin/sh
# Claude Desktop launcher for Arch / Artix / Aegix Linux.
#
# Extra Chromium/Electron flags go one per line in
#   ${XDG_CONFIG_HOME:-~/.config}/claude-desktop-flags.conf
# (lines starting with # are ignored). If that file exists, it fully decides
# the GPU flags. If it does not exist and the NVIDIA proprietary driver is in
# use on X11, the app runs with software rendering (--disable-gpu). GPU
# rendering on that driver either fails at startup ("eglInitialize ... Could
# not create a backing OpenGL context") or, with --use-angle=gl-egl, starts and
# then stops presenting frames: the window turns see-through or freezes on its
# last picture while the app keeps running. See the README.
#
# Secret storage: Chromium picks its keystore from XDG_CURRENT_DESKTOP and, on
# window managers it does not know (dwm, i3, sway, ...), falls back to an
# unencrypted store. The app then refuses to save SSH passwords and environment
# variables and keeps extension secrets unencrypted. So when a Secret Service
# provider (gnome-keyring, KeePassXC, pass-secret-service, ...) is present,
# the launcher adds --password-store=gnome-libsecret. It stays out of the way
# on KDE (Chromium selects KWallet itself) and whenever the conf file already
# sets --password-store. To opt out, put --password-store=basic in the conf.
conf="${XDG_CONFIG_HOME:-$HOME/.config}/claude-desktop-flags.conf"
flags=""
if [ -r "$conf" ]; then
  flags=$(grep -v '^[[:space:]]*#' "$conf" | tr '\n' ' ')
elif [ -e /proc/driver/nvidia/version ] && [ "${XDG_SESSION_TYPE:-x11}" != "wayland" ] && [ -z "$WAYLAND_DISPLAY" ]; then
  flags="--ozone-platform=x11 --disable-gpu"
fi

# True when something provides org.freedesktop.secrets: either a D-Bus
# service file that can start one on demand, or a provider already running.
has_secret_service() {
  grep -qsx 'Name=org.freedesktop.secrets' \
    "${CLAUDE_DESKTOP_DBUS_SERVICES:-/usr/share/dbus-1/services}"/*.service && return 0
  command -v dbus-send >/dev/null 2>&1 || return 1
  dbus-send --session --print-reply --dest=org.freedesktop.DBus \
    /org/freedesktop/DBus org.freedesktop.DBus.NameHasOwner \
    string:org.freedesktop.secrets 2>/dev/null | grep -q 'boolean true'
}

case " $flags $* " in
  *" --password-store"*) ;;
  *)
    case "$XDG_CURRENT_DESKTOP" in
      *KDE*) ;;
      *) has_secret_service && flags="$flags --password-store=gnome-libsecret" ;;
    esac
    ;;
esac

# shellcheck disable=SC2086
exec "${CLAUDE_DESKTOP_BIN:-/usr/lib/claude-desktop/claude-desktop}" $flags "$@"
