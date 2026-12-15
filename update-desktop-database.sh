#!/bin/sh

# The AppImage's bundled GLib is too old for Arch's desktop-file-utils.
unset LD_LIBRARY_PATH
exec /usr/bin/update-desktop-database "$@"
