printf '%s\n' \
'#!/bin/sh' \
'export LD_LIBRARY_PATH="/opt/nectarlink/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"' \
'export QT_PLUGIN_PATH="/opt/nectarlink/plugins${QT_PLUGIN_PATH:+:$QT_PLUGIN_PATH}"' \
'export QML2_IMPORT_PATH="/opt/nectarlink/qml${QML2_IMPORT_PATH:+:$QML2_IMPORT_PATH}"' \
'# Bundled Qt cannot load the distribution'\''s Fcitx plugin; Fcitx 5 also answers IBus.' \
'im="${QT_IM_MODULES:-${QT_IM_MODULE:-}}"' \
'case ";${im};" in' \
'    *";ibus;"*) ;;' \
'    *";fcitx"*) export QT_IM_MODULES="${im};ibus" ;;' \
'esac' \
'exec /opt/nectarlink/nectarlink-desktop "$@"' > nectarlink-desktop.sh
chmod +x nectarlink-desktop.sh
