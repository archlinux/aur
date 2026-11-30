#!/bin/bash
set -euo pipefail

APPDIR="/opt/wechat-devtools-linux"

DATA_DIR="${XDG_CONFIG_HOME:-${HOME}/.config}"
APP_NAME="$(jq -er '.name | strings | select(test("^[a-zA-Z0-9][a-zA-Z0-9._-]*$"))' \
    "${APPDIR}/resources/app.asar.unpacked/package.json")"

export WECHAT_DEVTOOLS_DIR="${APPDIR}/electron"
export APPDATA="${DATA_DIR}/${APP_NAME}/app"
export USERPROFILE="${APPDATA}"
export PATH="${APPDIR}/bin:${APPDIR}/electron:${PATH}"

mkdir -p "${APPDATA}"

# Keep the lock file in place so concurrent launchers always lock the same inode.
exec {stamp_lock}>>"${APPDATA}/.build_time.lock"
flock --exclusive "${stamp_lock}"

upstream_stamp="${APPDIR}/resources/.build_time"
cached_stamp="${APPDATA}/.build_time"
if [[ ! -f "${upstream_stamp}" ]]; then
    printf '%s: missing or invalid build marker: %s\n' "${0##*/}" "${upstream_stamp}" >&2
    exit 1
fi

update_stamp=true
clear_cache=false
if [[ -f "${cached_stamp}" ]]; then
    # Only cmp status 1 means the cached build differs; an I/O error is not an upgrade.
    if cmp -- "${cached_stamp}" "${upstream_stamp}" >/dev/null; then
        update_stamp=false
    else
        status=$?
        if (( status != 1 )); then
            exit "${status}"
        fi
        clear_cache=true
    fi
fi

if ${update_stamp}; then
    # Stage the new marker before deleting anything so a failed copy leaves caches intact.
    staged_stamp=$(mktemp "${cached_stamp}.XXXXXX")
    trap 'rm -f -- "${staged_stamp}"' EXIT
    cp -- "${upstream_stamp}" "${staged_stamp}"
    if ${clear_cache}; then
        rm -rf -- "${APPDATA}/WeappCache" "${APPDATA}/WeappVendor" "${DATA_DIR}/wechat_devtools"
    fi
    mv -fT -- "${staged_stamp}" "${cached_stamp}"
    trap - EXIT
fi

[[ -f "${APPDATA}/.install_path" ]] || echo "${APPDIR}" >"${APPDATA}/.install_path"

# Release the profile lock before handing off to the long-lived Electron process.
exec {stamp_lock}>&-

flags=()
flags_file="${DATA_DIR}/wechat-devtools-linux-flags.conf"
if [[ -f "${flags_file}" ]]; then
    while IFS= read -r line || [[ -n "${line}" ]]; do
        [[ "${line}" =~ ^[[:space:]]*($|#) ]] && continue
        flags+=("${line}")
    done <"${flags_file}"
fi

exec env LANG=zh_CN.UTF-8 "${APPDIR}/electron/electron" "${APPDIR}/resources/app" "${flags[@]}" "$@"
