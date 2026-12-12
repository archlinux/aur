#!/usr/bin/env bash
# 屏幕共享黑屏修复：预加载 libX11 hook（基于社区 wemeet-wayland-screenshare 方案）
#
# 安装位置：/opt/apps/com.qq.wecom.spark/files/x11hook/launch-wecom-x11hook.sh
# 由 launch.sh 末尾的 exec 调用；本脚本再用 exec 回到官方 launch-wecom.sh。
set -euo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
hook="$root/x11hook/wecom-x11-hook.so"

if [[ -f "$hook" ]]; then
  # 用冒号追加，保留原脚本注入的 ime-bridge.so
  export LD_PRELOAD="$hook${LD_PRELOAD:+:$LD_PRELOAD}"
fi

exec bash "$root/template/wecom-compat/scripts/launch-wecom.sh" "$@"
