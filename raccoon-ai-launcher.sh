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

# 优先用系统的 libgbm / libdrm。
#
# 上游 deb 在应用目录自带了一份旧的 libgbm.so.1 + libdrm.so.2，主二进制 RPATH=$ORIGIN
# 会让它们被优先加载。在 Arch（Mesa 26.x）上这套旧库会让 Electron 的 GPU 进程段错误
# （segfault at 0, ip 0x0），连续 3 次后 Chromium 直接 FATAL: GPU process isn't usable。
# 本包的 PKGBUILD 已经在打包时删掉了这两个自带库（改用系统库），所以下面这段只在
# 「还带着自带库」的旧安装上生效：检测到 APP_DIR 里还有 libgbm.so.1 或 libdrm.so.2
# 时，用 LD_PRELOAD 把系统库塞到最前面——主进程、GPU 进程、渲染进程都会继承，
# 实测窗口正常出现、GPU 进程不再崩溃。
#   - 只对 ldconfig 能解析到的系统库做预加载（没有就退回自带库）
#   - 保留用户原有的 LD_PRELOAD，追加在后面
#   - 设 RACCOON_NO_SYSTEM_LIBS=1 可禁用此行为
if [ "$RACCOON_NO_SYSTEM_LIBS" != '1' ] && \
   { [ -e "$APP_DIR/libgbm.so.1" ] || [ -e "$APP_DIR/libdrm.so.2" ]; }; then
    _preload=''
    for _lib in libgbm.so.1 libdrm.so.2; do
        # 优先 64 位条目（ldconfig -p 在多架构系统上会同时列出 lib32）
        _sys="$(ldconfig -p 2>/dev/null | awk -v lib="$_lib" '
            $1==lib { p=$NF; if (p ~ /lib32/) { if (!f) f=p } else { print p; exit } }
            END { if (f) print f }
        ')"
        if [ -n "$_sys" ] && [ -r "$_sys" ]; then
            _preload="${_preload:+$_preload }$_sys"
        fi
    done
    if [ -n "$_preload" ]; then
        export LD_PRELOAD="${_preload}${LD_PRELOAD:+ $LD_PRELOAD}"
    fi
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
