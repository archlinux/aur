#!/usr/bin/env bash
# 一键回滚：恢复企微原始启动链路，移除 x11hook 部署
set -euo pipefail
ROOT=/opt/apps/com.qq.wecom.spark/files
BAK=$(ls -1t "$ROOT"/launch.sh.bak-x11hook-* 2>/dev/null | head -1)
# pacman 安装的包里没有 .bak，用打包时保留的原始 launch.sh
if [[ -z "$BAK" && -f "$ROOT/x11hook/launch.sh.orig" ]]; then
  BAK="$ROOT/x11hook/launch.sh.orig"
fi

if [[ -z "$BAK" ]]; then
  echo "找不到 x11hook 备份，请手动确认 launch.sh 内容" >&2
  exit 1
fi

echo "使用备份：$BAK"
cp "$BAK" "$ROOT/launch.sh"
chmod 755 "$ROOT/launch.sh"
rm -rf "$ROOT/x11hook"
printf '' > /tmp/wecom-x11-hook-loaded.log 2>/dev/null || true
echo "已回滚。启动链路恢复为原始 launch-wecom.sh。"
