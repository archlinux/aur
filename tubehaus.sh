#!/bin/sh
# TubeHaus (Compose Desktop/skiko) crashes in SkTypeface_fontconfig::onOpenStream when
# fontconfig falls back to a bitmap (PCF) font such as xorg-fonts-misc or terminus-font.
# Hide non-scalable fonts from the app only; the system and user configs still apply.
if [ -z "${FONTCONFIG_FILE}" ]; then
  FONTCONFIG_FILE=/usr/share/tubehaus/fonts.conf
  export FONTCONFIG_FILE
fi
exec /opt/tubehaus/bin/TubeHaus "$@"
