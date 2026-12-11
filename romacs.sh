#!/usr/bin/bash
# Wrapper for romacs that sets the runtime root
export ROMACS_RUNTIME_ROOT=/usr/share/romacs
exec /usr/bin/romacs-vm-gui "$@"