# Maintainer: Display-HDMI <wjr2009945@163.com>
pkgname=ceru-music-bin
pkgver=2.8.0
pkgrel=2
pkgdesc='澜音 - 一款简洁优雅的跨平台音乐播放器，支持获取公开音乐信息和基于插件的播放功能。'
arch=('x86_64')
url='https://ceru.docs.shiqianjiang.cn/'
license=('AGPL-3.0-only')
# 使用系统 electron，不自带运行时。deb bundle 的是 Electron 45.3.2（ABI 150），
# Arch electron44 为 44.11.2（ABI 149）。差异不影响本包：这里的原生模块都走
# 稳定 ABI（better-sqlite3 / onnxruntime / external-media-integration 均为
# N-API，实测在 electron44 下可加载），electron44 已提供 gtk3、nss、alsa、
# avahi、cups、cairo、pango、wayland、x11、mesa、systemd-libs 等基础依赖。
#
# MPRIS（v2.8.0 实测状态）：
#   - 原生模块 external-media-integration 的 Linux MPRIS 仍然永远超时：
#     sys_media/linux.rs 的 run_mpris_worker() 只消费指令，从不 await
#     player.run()，D-Bus 名字能注册但任何查询都超时（playerctl 实测）。
#     故 prepare() 继续删除 native/，让 emi loader 走「未找到原生模块」分支。
#     注意：用系统 electron 时 loader 找的是 process.resourcesPath（实测为
#     /usr/lib/electron44/resources），不是本包的 resources/，所以 native/
#     就算装进去也永远加载不到；删掉只是省 3.9MB 和一个假的「已启用」预期。
#   - 上游 v2.8.0 已修好降级逻辑：只有原生模块存在时才 appendSwitch(
#     "disable-features","HardwareMediaKeyHandling,MediaSessionService")；
#     模块缺失时保留 Chromium mediaSession 作为 MPRIS 回退。删除 native/ 后
#     回退自动生效，不再需要替换 asar 字节。实测回退可用，但 D-Bus 名是
#     org.mpris.MediaPlayer2.chromium.instance<pid>（每次启动 pid 不同），
#     所以别用 playerctl -p 写死名字，直接不带 -p 或用 playerctl -l 取。
#   - 上游 v2.8.0 已修复 WM 关闭无视 closeToTray 的 bug（close handler 现在
#     preventDefault + hide，并用 before-quit 标志区分真实退出），不再需要补丁。
depends=(
    'electron44'           # 提供 /usr/bin/electron 与 electron44 运行时
    'at-spi2-core'       # 无障碍支持
    'libnotify'          # 桌面通知
    'libsecret'          # safeStorage / 钥匙环
    'libxss'             # 休眠时抑制屏幕保护
    'libxtst'            # XI2 手势
    'xdg-utils'          # xdg-open / xdg-settings
)
optdepends=('libayatana-appindicator: 托盘图标支持')
provides=('ceru-music')
conflicts=('ceru-music-appimage')

_appdir='/usr/lib/ceru-music'
_debname="ceru-music-${pkgver}-linux-amd64.deb"
_debdir='澜音'         # 上游 deb 内部目录名（中文）

# 上游 bug（MPRIS 永远超时）：native/external-media-integration/src/sys_media/
# linux.rs 的 run_mpris_worker() 从不 await player.run()，mpris-server 0.10 的
# object server 无人驱动，客户端任何方法调用即触发 local_server.rs 内部
# unwrap(SendError) panic。修复思路：select! 驱动 run()，让 object server 有人驱动。

source=("LICENSE::https://raw.githubusercontent.com/timeshiftsauce/CeruMusic/main/LICENSE")
source_x86_64=("${_debname}::https://github.com/timeshiftsauce/CeruMusic/releases/download/v${pkgver}/${_debname}")
sha256sums=('156192fbbc7e97514fc250480ed4bd1570f1a7f6e59420b088b4151a7e68431b')
sha256sums_x86_64=('9c8f407588b338f9107d0cf16f381c78011626aa4d16d83d6ec9736078bc8a37')

prepare() {
    # 只解出 app.asar 与 app.asar.unpacked，跳过 218MB 的 electron 二进制、
    # .pak、locales、v8/icu 快照等运行时文件（全部由 electron44 提供）。
    # 图标单独放在 usr/share/icons（v2.8.0 起不再放在 unpacked/resources/），
    # 一并解出，否则 hicolor 里没有 ceru-music.png，launcher 只能显示占位图标。
    mkdir -p "${srcdir}/debroot"
    bsdtar -xOf "${srcdir}/${_debname}" data.tar.xz \
        | bsdtar -x -C "${srcdir}/debroot" \
            "./opt/${_debdir}/resources/app.asar" \
            "./opt/${_debdir}/resources/app.asar.unpacked" \
            "./usr/share/icons/hicolor"

    # 上游原生模块 external-media-integration 的 Linux MPRIS 仍然有 bug（缺
    # player.run() 驱动，D-Bus 接口永远超时，见顶部注释），直接删掉。上游
    # v2.8.0 起「找不到原生模块才保留 Chromium mediaSession」的降级分支生效，
    # 删除后 MPRIS 由 Chromium mediaSession 完整提供（含封面）。
    rm -rf "${srcdir}/debroot/opt/${_debdir}/resources/app.asar.unpacked/native"

    # better-sqlite3 按 platform+arch 从 prebuilds/ 解析 .node，Arch(glibc,
    # x86_64) 只会用到 linux-x64.node，其余 7 个（win32/darwin/arm64/musl）
    # 共约 14 MiB 永远用不到
    local prebuilds="${srcdir}/debroot/opt/${_debdir}/resources/app.asar.unpacked/node_modules/better-sqlite3/prebuilds"
    find "$prebuilds" -type f -name '*.node' ! -name 'linux-x64.node' -delete

    # 明确不安装的资源及原因：
    #   app-update.yml  —— 自更新源指向 generic HTTP（update.cerumusic.top），
    #                      版本交给 pacman 管理，否则应用会覆盖包管理器文件
    #   package-type    —— 内容为 "deb" 会让 electron-updater 走 DebUpdater
    #                      并调用 dpkg；文件缺失时它会安全回退到
    #                      AppImageUpdater，因此不装
}

package() {
    # 1. 应用代码（足够 asar + 解包模块 better-sqlite3、资源文件）
    install -d "${pkgdir}${_appdir}/resources"
    cp -a "${srcdir}/debroot/opt/${_debdir}/resources/app.asar" \
        "${pkgdir}${_appdir}/resources/"
    cp -a "${srcdir}/debroot/opt/${_debdir}/resources/app.asar.unpacked" \
        "${pkgdir}${_appdir}/resources/"

    # 1.5 原生模块 external-media-integration（Linux MPRIS bug，见顶部注释）
    #     已在 prepare() 删除；Chromium mediaSession 自动作为 MPRIS 回退。

    # 2. 启动脚本：用系统 electron 加载 app.asar
    #    启动前读取用户自定义参数文件（约定同 code-flags.conf / electron-flags.conf）：
    #      ${XDG_CONFIG_HOME:-$HOME/.config}/ceru-music-flags.conf
    #    每行一个参数，空行与 # 开头的整行注释忽略。
    #    注意参数必须插在 app.asar 之前 —— Chromium/Electron 开关只有位于
    #    app 路径之前才会被 electron 本体识别；桌面入口与 ceru-music://
    #    深度链接传入的 "$@"（文件/URL）仍排在最后。
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/ceru-music" << EOF
#!/bin/bash
_flags=()
_conf="\${XDG_CONFIG_HOME:-\$HOME/.config}/ceru-music-flags.conf"
if [ -r "\$_conf" ]; then
    while IFS= read -r _line || [ -n "\$_line" ]; do
        # 去掉行首尾空白（read 按默认 IFS 折叠），允许手写缩进
        read -r _line <<< "\$_line"
        [ -z "\$_line" ] && continue
        case "\$_line" in '#'*) continue ;; esac
        _flags+=("\$_line")
    done < "\$_conf"
fi
exec /usr/bin/electron44 "\${_flags[@]}" ${_appdir}/resources/app.asar "\$@"
EOF

    # 3. 图标：deb 在 usr/share/icons/hicolor 下自带 16~1024 全套
    install -d "${pkgdir}/usr/share/icons"
    cp -a "${srcdir}/debroot/usr/share/icons/hicolor" "${pkgdir}/usr/share/icons/"

    # 4. 桌面入口
    # 注意 StartupWMClass 用 ceru-music 而非上游 deb 写的「澜音」：
    # WM_CLASS 取自 app.asar 内 package.json 的 name 字段，实测为 ceru-music
    #
    # 关于 Name 的本地化：GLib 在无匹配 locale 变体时会回退到无后缀的
    # Name=，故默认值用英文（Ceru Music），中文 locale 再补
    # Name[zh_CN]/Name[zh]=澜音。只写 Name[en] 是无效的
    # （en_US/en_GB/C.UTF-8 等都会落到默认值），因此不再单独写英文变体。
    # 另加 Keywords 兜底，让 fuzzel/rofi/gnome 在中英文环境都能搜到。
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/ceru-music.desktop" << EOF
[Desktop Entry]
Name=Ceru Music
Name[zh_CN]=澜音
Name[zh]=澜音
GenericName=Music Player
GenericName[zh_CN]=音乐播放器
Comment=${pkgdesc}
Keywords=ceru;cerumusic;music;audio;player;sound;音乐;播放器;音源;歌曲;
Exec=ceru-music %U
Icon=ceru-music
Terminal=false
Type=Application
StartupNotify=true
StartupWMClass=ceru-music
Categories=Audio;Music;AudioVideo;
MimeType=audio/mpeg;audio/mp3;audio/x-mp3;audio/flac;audio/x-flac;audio/ogg;audio/x-vorbis+ogg;audio/x-wav;audio/mp4;audio/aac;audio/x-matroska;
EOF

    # 5. ceru-music:// 深度链接处理器
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/ceru-music-scheme-handler.desktop" << EOF
[Desktop Entry]
Name=Ceru Music
Name[zh_CN]=澜音
Comment=Open ceru-music:// links
Exec=ceru-music %u
Icon=ceru-music
Type=Application
Terminal=false
NoDisplay=true
Categories=Audio;Music;
MimeType=x-scheme-handler/ceru-music;x-scheme-handler/cerumusic;
EOF

    # 6. .ceru / .ceru-music 项目文件关联
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/mime/packages/ceru-music.xml" << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/x-ceru-music">
    <comment>Ceru Music project file</comment>
    <glob pattern="*.ceru"/>
    <glob pattern="*.ceru-music"/>
  </mime-type>
</mime-info>
EOF

    # 7. AppStream 元数据（上游未提供）
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/metainfo/ceru-music.metainfo.xml" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<component type="desktop-application">
  <id>ceru-music.desktop</id>
  <metadata_license>CC0-1.0</metadata_license>
  <project_license>AGPL-3.0-only</project_license>
  <name>澜音</name>
  <name xml:lang="en">Ceru Music</name>
  <summary>简洁优雅的音乐播放器</summary>
  <description>
    <p>澜音是一个跨平台音乐播放器，支持获取公开音乐信息和基于插件的播放功能。</p>
  </description>
  <launchable type="desktop-id">ceru-music.desktop</launchable>
  <url type="homepage">${url}</url>
  <url type="bugtracker">https://github.com/timeshiftsauce/CeruMusic/issues</url>
  <categories>
    <category>Audio</category>
    <category>Music</category>
    <category>AudioVideo</category>
  </categories>
  <provides>
    <binary>ceru-music</binary>
  </provides>
  <replaces>
    <id>ceru-music-appimage</id>
  </replaces>
  <supports>
    <mime-type>audio/mpeg</mime-type>
    <mime-type>audio/flac</mime-type>
    <mime-type>audio/ogg</mime-type>
    <mime-type>audio/x-wav</mime-type>
    <mime-type>audio/mp4</mime-type>
    <mime-type>application/x-ceru-music</mime-type>
  </supports>
</component>
EOF

    # 8. 许可证（electron 自身的许可证由 electron44 提供）
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
