#!/usr/bin/env bash
set -Eeuo pipefail

readonly APP_DIR="/opt/discord-phoenix"
readonly LOADER_LIB="${APP_DIR}/lib/libphoenix.so"
readonly CLIENT_BIN="${APP_DIR}/bin/discord-phoenix"

if [[ ! -r "${LOADER_LIB}" ]]; then
  printf >&2 "Missing Sunbird preload library: %s\n" "${LOADER_LIB}"
  exit 1
fi

if [[ ! -x "${CLIENT_BIN}" ]]; then
  printf >&2 "Missing Discord Phoenix binary: %s\n" "${CLIENT_BIN}"
  exit 1
fi

while (( $# > 0 )); do
  case "$1" in
    --no-runtime|--gate-only)
      export SUNBIRD_GATE_ONLY=1
      shift
      ;;
    *)
      break
      ;;
  esac
done

export LD_PRELOAD="${LOADER_LIB}${LD_PRELOAD:+:${LD_PRELOAD}}"
exec "${CLIENT_BIN}" "$@"
