#!/bin/sh
unset ELECTRON_RUN_AS_NODE

# 让 X11 的 WM_CLASS 与 Wayland 的 app_id 都匹配 croli.desktop。
export CHROME_DESKTOP='croli.desktop'

exec /opt/Croli/croli \
  --ozone-platform-hint=auto \
  --enable-wayland-ime \
  "$@"
