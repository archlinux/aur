#!/bin/bash
set -o pipefail
_APPDIR=/usr/lib/@appname@
_RUNNAME="${_APPDIR}/@runname@"
if [ ! -f "${_APPDIR}/appdata.tar.gz" ];then
  echo "not found"
else
if [ ! -d "${_APPDIR}/appdata/@runname@" ];then
	mkdir -p "${_APPDIR}/appdata"
	touch "${_APPDIR}/appdata/@date@.txt"
	bsdtar -xf  "${_APPDIR}/appdata.tar.gz" -C "${_APPDIR}"
elif [ ! -f "${_APPDIR}/appdata/@date@.txt" ];then
	mkdir -p "${_APPDIR}/appdata"
	touch "${_APPDIR}/appdata/@date@.txt"
	bsdtar -xf  "${_APPDIR}/appdata.tar.gz" -C "${_APPDIR}"
fi
export PATH="${_APPDIR}${PATH:+:$PATH}"
export LD_LIBRARY_PATH="${_APPDIR}:${_APPDIR}/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export QT_PLUGIN_PATH="${_APPDIR}/plugins${QT_PLUGIN_PATH:+:$QT_PLUGIN_PATH}"
export QML_IMPORT_PATH="${_APPDIR}/qml${QML_IMPORT_PATH:+:$QML_IMPORT_PATH}"
export QML2_IMPORT_PATH="${_APPDIR}/qml${QML2_IMPORT_PATH:+:$QML2_IMPORT_PATH}"
export QT_QPA_PLATFORMTHEME="gtk2"
if [ `id -u` -eq 0 ];then
	echo "You are a super admin"
	env QTWEBENGINE_DISABLE_SANDBOX=1 exec "${_APPDIR}/@runname@" "$@" || exit $?
	else
		echo "You are a common user"
		cd "${_APPDIR}" || { echo "Failed to change directory to ${_APPDIR}"; exit 1; }
		exec "${_RUNNAME}" "$@" || exit $?
	fi
fi
