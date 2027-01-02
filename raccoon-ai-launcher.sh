#!/bin/sh
# 商汤小浣熊 Raccoon Work 的 Arch 打包启动器。
#
# 官方 deb 把应用装在 /opt/商汤小浣熊，本包统一搬到 ASCII 路径 /opt/xiaohuanxiong-ai-bin
# （避免中文路径带来的 locale/打包工具兼容问题）。官方 /opt/商汤小浣熊/raccoon-ai 只有一行：
#   exec "$(readlink -f "$0").bin" --ozone-platform=x11 --disable-gpu "$@"
# 这里保持完全相同的默认参数，只补两处 Linux 桌面上常见、官方脚本没处理的点：
#   1) GTK 输入法模块：GTK 在进程启动阶段读 GTK_IM_MODULE 决定加载哪个输入法模块。
#      系统只给 Qt 配了输入法却没给 GTK 配时，界面正常但中文打不进去。
#      未设置时按 XMODIFIERS / QT_IM_MODULE 推断（只认 fcitx / fcitx5 / ibus）。
#   2) 调用方显式传过 --ozone-platform= 就尊重，不再追加默认的 x11。
# 另外：官方默认带 --disable-gpu（禁 GPU 加速）；设 RACCOON_ENABLE_GPU=1 可去掉它。

APP_DIR='/opt/xiaohuanxiong-ai-bin'
APP_BIN="$APP_DIR/raccoon-ai.bin"

if [ ! -x "$APP_BIN" ]; then
    echo "商汤小浣熊：找不到可执行文件 $APP_BIN，请重新安装 raccoon-ai 包。" >&2
    exit 127
fi

# 补齐 GTK 输入法模块（已设值一律尊重）
if [ -z "$GTK_IM_MODULE" ]; then
    case "$XMODIFIERS" in
        *@im=fcitx*) export GTK_IM_MODULE=fcitx ;;
        *@im=ibus*)  export GTK_IM_MODULE=ibus ;;
        *)
            case "$QT_IM_MODULE" in
                fcitx*) export GTK_IM_MODULE=fcitx ;;
                ibus)   export GTK_IM_MODULE=ibus ;;
            esac
            ;;
    esac
fi

# 与官方一致的默认参数：--ozone-platform=x11（Wayland 会话走 XWayland）
if [ "$RACCOON_ENABLE_GPU" = '1' ]; then
    case " $* " in
        *' --ozone-platform='*) ;;
        *) set -- --ozone-platform=x11 "$@" ;;
    esac
else
    case " $* " in
        *' --ozone-platform='*) set -- --disable-gpu "$@" ;;
        *) set -- --ozone-platform=x11 --disable-gpu "$@" ;;
    esac
fi

exec "$APP_BIN" "$@"
