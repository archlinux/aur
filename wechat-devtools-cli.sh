#!/bin/bash
# CLI 与 GUI 通过用户目录下的 app/Default 交换运行状态。

set -euo pipefail

APPDIR="/opt/wechat-devtools-linux"

DATA_DIR="${XDG_CONFIG_HOME:-${HOME}/.config}"
APP_NAME="$(jq -er '.name | strings | select(test("^[a-zA-Z0-9][a-zA-Z0-9._-]*$"))' \
    "${APPDIR}/resources/app.asar.unpacked/package.json")"

export WECHAT_DEVTOOLS_DIR="${APPDIR}/electron"
export APPDATA="${DATA_DIR}/${APP_NAME}"
export USERPROFILE="${APPDATA}"
export PATH="${APPDIR}/bin:${APPDIR}/electron:${PATH}"

mkdir -p "${APPDATA}/app/Default"

cd "${APPDIR}/bin"
# 上游 Node 入口为 CLI 注入 --electron，并补齐 cwd 环境变量。
exec "${APPDIR}/bin/node" \
    "${APPDIR}/resources/app.asar.unpacked/js/common/cli/index.js" "$@"
