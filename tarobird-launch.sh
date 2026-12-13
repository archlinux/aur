#!/bin/sh
# TaroBird 桌面启动器：确保本机 host 在运行，再生成一次性浏览器配对链接并用
# 默认浏览器打开。上游 Linux 端没有桌面 App，Web 客户端就是官方交互方式。
set -u

log_dir="${XDG_CACHE_HOME:-$HOME/.cache}/tarobird"
mkdir -p "${log_dir}"
log="${log_dir}/launcher.log"

fail() {
  printf '%s\n' "$*" >>"${log}" 2>/dev/null
  if command -v notify-send >/dev/null 2>&1; then
    notify-send -a TaroBird -i tarobird "TaroBird 启动失败" "$*"
  fi
  printf '%s\n' "$*" >&2
  exit 1
}

json_expr() {
  node -e '
    let s = "";
    process.stdin.on("data", (d) => (s += d));
    process.stdin.on("end", () => {
      try {
        const j = JSON.parse(s);
        process.stdout.write(String(eval(process.argv[1]) ?? ""));
      } catch {}
    });
  ' "$1"
}

host_running() {
  tarobot status --json 2>>"${log}" |
    node -e '
      let s = "";
      process.stdin.on("data", (d) => (s += d));
      process.stdin.on("end", () => {
        try {
          const j = JSON.parse(s);
          process.exit(j.service && j.service.running ? 0 : 1);
        } catch {
          process.exit(1);
        }
      });
    '
}

if ! host_running; then
  tarobot start >>"${log}" 2>&1 ||
    fail "无法启动主机：$(tail -n 2 "${log}" | tr '\n' ' ')"
  i=0
  until host_running; do
    i=$((i + 1))
    [ "${i}" -ge 30 ] && fail "主机启动超时，详见 ${log}"
    sleep 0.5
  done
fi

link="$(tarobot pair --browser --json 2>>"${log}" | json_expr 'j.link')"
[ -n "${link}" ] ||
  fail "无法生成浏览器配对链接：$(tail -n 2 "${log}" | tr '\n' ' ')"

xdg-open "${link}" >>"${log}" 2>&1 &

if command -v notify-send >/dev/null 2>&1; then
  notify-send -a TaroBird -i tarobird "TaroBird" \
    "已打开浏览器。点击「配对此设备」后，在终端运行：tarobot devices approve <8位配对码>"
fi
