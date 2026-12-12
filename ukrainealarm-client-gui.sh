#!/bin/sh

# A manually started client or the system service may already serve the GUI.
if [ -z "$(ss -H -xl 'src = /tmp/ukrainealarm.sock')" ] &&
    ! systemctl --system --quiet is-active ukrainealarm-client.service; then
    systemctl --user start ukrainealarm-client.service
fi

exec /usr/lib/ukrainealarm-client-gui/ukrainealarm-client-gui "$@"
