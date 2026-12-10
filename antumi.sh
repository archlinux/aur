#!/bin/sh
unset ELECTRON_RUN_AS_NODE

# 让 X11 的 WM_CLASS 与 Wayland 的 app_id 都匹配 antumi.desktop。
export CHROME_DESKTOP='antumi.desktop'

exec /opt/Antumi/antumi \
  --ozone-platform-hint=auto \
  --enable-wayland-ime \
  "$@"
