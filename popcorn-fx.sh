#!/bin/bash
set -o pipefail
_APPDIR="/usr/lib/@appname@"
_RUNNAME="${_APPDIR}/@runname@"
export PATH="${_APPDIR}:${_APPDIR}/main/runtimes/@java_ver@/jre/bin${PATH:+:$PATH}"
export LD_LIBRARY_PATH="${_APPDIR}/main/@appver@:${_APPDIR}/main/runtimes/@java_ver@/jre/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
cd "${_APPDIR}" || { echo "Failed to change directory to ${_APPDIR}"; exit 1; }
exec "${_RUNNAME}" "$@" || exit $?