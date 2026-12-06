# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=solomd
pkgver=5.5.0
pkgrel=1
pkgdesc="Lightweight local-first Markdown and plain text editor with AI and vault sync"
arch=('x86_64' 'aarch64')
url="https://solomd.app"
license=('MIT')
# 同一上游在 AUR 的 deb / AppImage 重打包，互斥
conflicts=('solomd-bin' 'solomd-arch-bin')
# readelf -d 的实际 NEEDED 逐条列出；webkit2gtk-4.1 同时提供
# libwebkit2gtk-4.1.so.0 与 libjavascriptcoregtk-4.1.so.0
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'gtk3' 'libsoup3' 'wayland'
         'webkit2gtk-4.1' 'xz' 'zlib')
optdepends=('pandoc: bibliography and citation export (--citeproc)'
            'wl-clipboard: clipboard image paste on Wayland'
            'xclip: clipboard image paste on X11'
            'xdg-utils: set SoloMD as the default Markdown editor')
options=('!strip' '!debug')

# source 写完整字面 URL：updater 遇到含 shell 变量的 URL 会跳过更新
# （pkgbuild_editor._update_source_field），用 ${pkgver} 模板会让
# update_source_url 静默失效。上游文件名已含版本号，SRCDEST 不会命中旧缓存。
# LICENSE 走 main 而非 v${pkgver}：deb 不含上游 MIT 全文，旧 tag 删除还会断构建
source=("LICENSE::https://raw.githubusercontent.com/zhitongblog/solomd/main/LICENSE")
source_x86_64=("https://github.com/zhitongblog/solomd/releases/download/v5.5.0/SoloMD_5.5.0_amd64.deb")
source_aarch64=("https://github.com/zhitongblog/solomd/releases/download/v5.5.0/SoloMD_5.5.0_arm64.deb")
b2sums=('641e9d73557ac2df2e994a60e8dabdff4af685eb9f4aab1684b2d4cc3492b2ea6463c7f02a99522cf2699b33957e6f2eaef3c0e879ce8b539b19e1b26217f68b')
b2sums_x86_64=('d19f3b656b6d6278462838db4f3ca3dfa1bd7b0dae20b19cfb3b066ed454face8fa64c1b9c26725538b90ff3668976c5426f5fe2149fc918f378861e7ea16b24')
b2sums_aarch64=('9f7aa5ee064cb28e743385378a8acbd125c8365b9805171f14e165be98760da2b4363feb1c6ceff8b3ba4198a8ed3ba1df698d4f4bb6e07db914086ed0c200e4')

package() {
    bsdtar --no-same-owner -xf data.tar.* -C "${pkgdir}/"

    # 上游 deb 的 desktop 缺 %F：应用内“设为默认 Markdown 编辑器”会执行
    # `xdg-mime default SoloMD.desktop`，没有 %F 时双击 .md 不会把路径传给进程，
    # main.rs 取不到 initial_file，只会打开空窗口。MimeType 同步补上
    # set_default.rs 里声明的三种 Markdown 类型。
    # 文件名必须保持 SoloMD.desktop：set_default.rs 以该字面量调用 xdg-mime。
    sed -i \
        -e 's|^Exec=.*|Exec=/usr/bin/SoloMD %F|' \
        -e 's|^Categories=.*|Categories=Office;TextEditor;|' \
        -e 's|^MimeType=.*|MimeType=text/markdown;text/x-markdown;application/x-markdown;|' \
        "${pkgdir}/usr/share/applications/SoloMD.desktop"

    # Windows 专用资源：set_default.rs 的 file_icon.ico 读取逻辑整体位于
    # #[cfg(target_os = "windows")]，Linux 构建不会引用
    rm -f "${pkgdir}/usr/lib/SoloMD/icons/file_icon.ico"
    rmdir "${pkgdir}/usr/lib/SoloMD/icons" 2>/dev/null || true

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
