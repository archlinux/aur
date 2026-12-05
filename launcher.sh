#!/usr/bin/env bash

set -u

XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
FLAGS_FILE="${XDG_CONFIG_HOME}/antigravity-server-bin-beta-flags.conf"

declare -a AG_USER_FLAGS=()

if [[ -f "$FLAGS_FILE" ]]; then
    while read -r line || [[ -n "$line" ]]; do
        trimmed="${line#"${line%%[![:space:]]*}"}"
        trimmed="${trimmed%"${trimmed##*[![:space:]]}"}"

        if [[ -n "$trimmed" && ! "$trimmed" =~ ^# ]]; then
            AG_USER_FLAGS+=("$trimmed")
        fi
    done < "$FLAGS_FILE"
fi

# 用「未定义才回退」而非 `${VAR:-默认}`：systemd 的 `Environment=` 空赋值
# 语义是清空变量，`:-` 会把空值当成未设置又填回默认路径，掩盖用户的显式意图
export ABV_DIST_PATH="${ABV_DIST_PATH-/opt/antigravity-server-bin-beta/dist}"
exec /opt/antigravity-server-bin-beta/antigravity-server "${AG_USER_FLAGS[@]}" "$@"
