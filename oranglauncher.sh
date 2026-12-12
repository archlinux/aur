#!/bin/sh
set -eu

LIBDIR="/usr/lib/oranglauncher"

for p in \
  "${LIBDIR}/PySide6/Qt/libexec/QtWebEngineProcess" \
  "${LIBDIR}/PySide6/Qt/bin/QtWebEngineProcess" \
  "${LIBDIR}/QtWebEngineProcess" \
  "${LIBDIR}/PySide6/QtWebEngineProcess" \
  "/usr/lib/qt6/libexec/QtWebEngineProcess"
do
  if [ -x "$p" ]; then
    export QTWEBENGINEPROCESS_PATH="${QTWEBENGINEPROCESS_PATH:-$p}"
    break
  fi
done

for r in \
  "${LIBDIR}/PySide6/Qt/resources" \
  "${LIBDIR}" \
  "${LIBDIR}/PySide6/resources" \
  "/usr/share/qt6/resources"
do
  if [ -f "$r/qtwebengine_resources.pak" ]; then
    export QTWEBENGINE_RESOURCES_PATH="${QTWEBENGINE_RESOURCES_PATH:-$r}"
    break
  fi
done

for l in \
  "${LIBDIR}/PySide6/Qt/translations/qtwebengine_locales" \
  "${LIBDIR}/qtwebengine_locales" \
  "${LIBDIR}/PySide6/Qt/resources/qtwebengine_locales" \
  "/usr/share/qt6/translations/qtwebengine_locales"
do
  if [ -d "$l" ]; then
    export QTWEBENGINE_LOCALES_PATH="${QTWEBENGINE_LOCALES_PATH:-$l}"
    break
  fi
done

if [ -x "${LIBDIR}/launcher.bin" ]; then
  exec "${LIBDIR}/launcher.bin" "$@"
fi

if [ -d "${LIBDIR}/vendor" ]; then
  export PYTHONPATH="${LIBDIR}/vendor${PYTHONPATH:+:${PYTHONPATH}}"
fi

exec python3 "${LIBDIR}/launcher.py" "$@"
