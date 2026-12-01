#!/usr/bin/env bash

set -euo pipefail

/usr/lib/thorium-browser/check-cpu-support runtime

if [[ ${XDG_CONFIG_HOME:-} != /* ]]; then
	if [[ ${HOME:-} != /* ]]; then
		printf 'An absolute HOME is required for the default configuration directory.\n' >&2
		exit 1
	fi
	XDG_CONFIG_HOME="${HOME}/.config"
fi
export XDG_CONFIG_HOME

name=thorium
flags_file="${XDG_CONFIG_HOME}/${name}-flags.conf"

lines=()
if [[ -f ${flags_file} ]]; then
	mapfile -t lines < "${flags_file}"
fi

flags=()
for line in "${lines[@]}"; do
	if [[ ${line} == -- ]]; then
		printf '%s must not contain an option terminator.\n' "${flags_file}" >&2
		exit 1
	fi
	if [[ ${line} =~ [^[:space:]] && ! ${line} =~ ^[[:space:]]*#.* ]]; then
		flags+=("${line}")
	fi
done

exec /opt/thorium-browser/thorium-browser "${flags[@]}" "$@"
