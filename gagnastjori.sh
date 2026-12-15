#!/bin/sh
# Command line of the packaged Gagnastjori (user, group, server, ... commands).
# Run as root, it uses the configuration, master key and application database
# of the service and drops to the gagnastjori user.

: "${MOJO_CONFIG:=/etc/gagnastjori/gagnastjori.yml}"
: "${MOJO_MODE:=production}"
export MOJO_CONFIG MOJO_MODE

app=/usr/share/gagnastjori/bin/gagnastjori

if [ "$(id -u)" -eq 0 ]; then
    if [ -r /etc/gagnastjori/env ]; then
        set -a
        . /etc/gagnastjori/env
        set +a
    fi
    cd /var/lib/gagnastjori || exit 1
    exec runuser -u gagnastjori -- "$app" "$@"
fi

exec "$app" "$@"
