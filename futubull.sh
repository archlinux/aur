#!/bin/sh

export FTNN_HOME=/opt/futubull-desktop
# libftstdui exports its own FreeType symbols. Prefer the host ABI for fontconfig.
export LD_PRELOAD="libfreetype.so.6${LD_PRELOAD:+:$LD_PRELOAD}"
export LD_LIBRARY_PATH="$FTNN_HOME:$FTNN_HOME/lib:$FTNN_HOME/plugins/platforms${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export QT_PLUGIN_PATH="$FTNN_HOME/plugins${QT_PLUGIN_PATH:+:$QT_PLUGIN_PATH}"
cd "$FTNN_HOME" || exit 1
exec ./FTNN "$@"
