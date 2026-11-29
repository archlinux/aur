#!/bin/bash
# wolai 的启动器：系统的 electron（Arch 的 electron = 当前最新的 electronNN）跑 /usr/lib/wolai/app.asar。
# flags 一行一个，读 ${XDG_CONFIG_HOME:-~/.config}/wolai-flags.conf（# 开头的行与空行跳过），排在命令行参数前面。
set -e
flags_file="${XDG_CONFIG_HOME:-$HOME/.config}/wolai-flags.conf"
flags=()
if [[ -r "$flags_file" ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        [[ "$line" =~ ^[[:space:]]*(#|$) ]] || flags+=("$line")
    done < "$flags_file"
fi
export ELECTRON_IS_DEV=0 ELECTRON_FORCE_IS_PACKAGED=true ELECTRON_DISABLE_SECURITY_WARNINGS=true NODE_ENV=production
cd /usr/lib/wolai
exec electron /usr/lib/wolai/app.asar "${flags[@]}" "$@"
