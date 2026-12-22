#!/bin/sh
# Runs the HybridSocial release with the server's settings, e.g.
#   sudo -u hybridsocial hybridsocial rpc 'IO.puts(:ok)'
set -a
. /etc/hybridsocial/hybridsocial.env
set +a
export HOME=/var/lib/hybridsocial RELEASE_TMP=/var/lib/hybridsocial/tmp UPLOADS_DIR=/var/lib/hybridsocial/uploads BACKUPS_DIR=/var/lib/hybridsocial/backups
exec /usr/lib/hybridsocial/backend/bin/hybridsocial "$@"
