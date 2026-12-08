#!/bin/sh
# Starts the extracted QuickBuds AppImage installed in /opt/quickbuds.

export APPDIR=/opt/quickbuds
# The app takes APPIMAGE as the command that starts it. It writes this path into its
# autostart entry, and it removes the bundled GTK settings from programs such as the
# browser. /usr/bin is not writable, so the app does not try to update itself.
export APPIMAGE=/usr/bin/quickbuds

exec "$APPDIR/AppRun" "$@"
