#!/usr/bin/env bash
set -Eeuo pipefail

readonly APP_DIR="/opt/discord-phoenix"
readonly LAUNCHER_BIN="/usr/bin/discord-phoenix"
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

repair_autostart_entry() {
  local config_dir="${XDG_CONFIG_HOME:-${HOME:+${HOME}/.config}}"
  local autostart_file=""
  local updated=0
  local tmp_file=""
  local line=""
  local suffix=""
  local -a lines=()

  [[ -n "${config_dir}" ]] || return 0
  autostart_file="${config_dir}/autostart/com.discord.libdiscord.desktop"
  [[ ! -L "${autostart_file}" && -f "${autostart_file}" && -r "${autostart_file}" && -w "${autostart_file}" ]] || return 0

  while IFS= read -r line || [[ -n "${line}" ]]; do
    if [[ "${line}" == "Exec=${CLIENT_BIN}"* ]]; then
      suffix="${line#"Exec=${CLIENT_BIN}"}"
      if [[ -z "${suffix}" || "${suffix}" == [[:space:]]* ]]; then
        lines+=("Exec=${LAUNCHER_BIN}${suffix}")
        updated=1
        continue
      fi
    elif [[ "${line}" == "Exec=\"${CLIENT_BIN}\""* ]]; then
      suffix="${line#"Exec=\"${CLIENT_BIN}\""}"
      if [[ -z "${suffix}" || "${suffix}" == [[:space:]]* ]]; then
        lines+=("Exec=\"${LAUNCHER_BIN}\"${suffix}")
        updated=1
        continue
      fi
    fi
    lines+=("${line}")
  done < "${autostart_file}"

  (( updated )) || return 0

  tmp_file="$(mktemp "${autostart_file}.XXXXXX")" || return 0
  chmod --reference="${autostart_file}" "${tmp_file}" 2>/dev/null || chmod 0644 "${tmp_file}" 2>/dev/null || true
  if printf '%s\n' "${lines[@]}" > "${tmp_file}" && mv -f -- "${tmp_file}" "${autostart_file}"; then
    return 0
  fi

  rm -f -- "${tmp_file}" 2>/dev/null || true
}

repair_autostart_entry

# Override Discord's autostart Exec discovery (/proc/self/exe) so generated entries use this launcher
export APPDIR="${APP_DIR}"
export APPIMAGE="${LAUNCHER_BIN}"
export LD_PRELOAD="${LOADER_LIB}${LD_PRELOAD:+:${LD_PRELOAD}}"
exec "${CLIENT_BIN}" "$@"
