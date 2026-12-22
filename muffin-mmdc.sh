#!/bin/sh
# The bundled fontconfig may lack a default system config path.
if [ -z "${FONTCONFIG_FILE:-}" ] && [ -r /etc/fonts/fonts.conf ]; then
  export FONTCONFIG_FILE=/etc/fonts/fonts.conf
fi

exec /opt/muffin-editor/muffin-mmdc "$@"
