#!/bin/sh

# NOTE：Force X11 because under Wayland, the desktop pet window gets stuck in the center of the screen and cannot be moved or interacted with.

exec electron44 --ozone-platform=x11 /usr/share/bug-clicker/app.asar "$@"
