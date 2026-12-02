#!/bin/sh
# Launch through the fallback environment guard; see envguard.c for the
# oversized configuration string it protects against.
exec env LD_PRELOAD=/usr/lib/mimo-desktop-intl-bin/envguard.so \
  "/opt/Xiaomi MiMo AI/xiaomi-mimo-desktop-ai" "$@"
