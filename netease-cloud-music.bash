#!/bin/sh
# Launcher for the netease-cloud-music 1.2.0.3 Deepin build.
#
# The real binary is unchanged except for the eapi patch.  It uses the system
# Qt/VLC stack and the QCEF built into this package under lib/, so no old Qt
# libraries are placed on LD_LIBRARY_PATH.
HERE="$(dirname "$(readlink -f "${0}")")"

# Arch's Qt 5 plugin locations.  1.2.0.3 was compiled against Qt 5.11 and is
# ABI-compatible with the system Qt 5.15; QCEF is built against the same Qt.
export QT_PLUGIN_PATH=/usr/lib/qt/plugins
export QT_QPA_PLATFORM_PLUGIN_PATH=/usr/lib/qt/plugins/platforms

# QCEF/CEF and this client use the X11/XWayland path.  Allow an explicit
# override, but default to xcb so a Wayland session does not abort.
export QT_QPA_PLATFORM="${QT_QPA_PLATFORM:-xcb}"

# Qt 5 does not inherit the Plasma/GNOME display scale on xcb/XWayland,
# while QCEF derives its window geometry and page zoom from Qt's
# devicePixelRatioF().  Bridge the desktop scale into QT_SCALE_FACTOR so Qt
# and CEF agree; explicit Qt scaling variables are left untouched by the
# detector.  Do not pass --force-device-scale-factor: it scales only CEF and
# makes Qt and QCEF disagree about the window size.
NCM_QT_SCALE=$("$HERE/qt-scale-detect.sh" 2>/dev/null) || NCM_QT_SCALE=
if [ -n "$NCM_QT_SCALE" ]; then
    export QT_SCALE_FACTOR="$NCM_QT_SCALE"
fi

# The bundled QCEF is private to this package.  Add only its library directory
# to the loader path (libqcef.so.1); Qt and VLC still come from the system.
# QCEF_INSTALL_PATH points CEF at the resources shipped in lib/qcef.
export LD_LIBRARY_PATH="${HERE}/lib${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}"
export QCEF_INSTALL_PATH="${HERE}/lib/qcef"

# libnetease-ostream-compat.so:
#   supplies the old wchar_t ostream operator required by qcef 1.1.8.
# libnetease-patch.so:
#   fixes the server's FLAC Content-Type for VLC and drops launcher-only
#   environment variables before spawning xdg-open and other child programs.
export LD_PRELOAD="${HERE}/libnetease-ostream-compat.so:${HERE}/libnetease-patch.so${LD_PRELOAD:+:${LD_PRELOAD}}"

exec "${HERE}/netease-cloud-music" "$@"
