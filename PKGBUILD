# Maintainer: mensylisir <710080675@qq.com>
#
# 上游只发 Linux x86_64 的 tar.gz（macOS/Windows 是 dmg/exe），没有 aarch64。
# 自带 lib/（libX11、libxkbcommon 等）靠 RPATH $ORIGIN/../lib 加载，所以必须
# 保持 bin/ + lib/ + libexec/ 的相对结构，这里原样装到 /opt/zed-markdown。
# 上游仓库没有 LICENSE，包内只有 licenses.md（主题许可），故标记 unknown。

pkgname=zed-markdown-bin
pkgver=0.8.0
pkgrel=1
pkgdesc='Fast Markdown editor with side-by-side preview, built on Rust GPUI'
arch=('x86_64')
url='https://github.com/bluishglc/zed-markdown'
license=('unknown')
depends=('fontconfig' 'freetype2' 'gcc-libs' 'glibc' 'vulkan-icd-loader' 'zlib')
options=('!strip' '!debug')
source_x86_64=("ZedMarkdown-${pkgver}-x86_64.tar.gz::https://github.com/bluishglc/zed-markdown/releases/download/v${pkgver}/ZedMarkdown-${pkgver}-x86_64.tar.gz")
sha256sums_x86_64=('f0ce1f5ac8d9bc1b451b00399b06d348159f36c0cbbffb6bd3f4f5b97fd0c885')

package() {
    local _app="${srcdir}/zed-markdown.app"

    install -dm755 "${pkgdir}/opt" "${pkgdir}/usr/bin" \
        "${pkgdir}/usr/share/applications"

    cp -a "${_app}" "${pkgdir}/opt/zed-markdown"
    chmod 755 "${pkgdir}/opt/zed-markdown/bin/zed-markdown" \
        "${pkgdir}/opt/zed-markdown/libexec/zed-markdown-editor"
    # 这两个脚本只用于把归档装进 ~/.local，系统包里没有意义。
    rm -f "${pkgdir}/opt/zed-markdown/install.sh" \
        "${pkgdir}/opt/zed-markdown/uninstall.sh"

    # RPATH 是 $ORIGIN/../lib，二进制必须留在 /opt 的 bin/ 里；
    # 通过 /usr/bin 的符号链接启动时 $ORIGIN 仍按真实路径解析。
    if ! readelf -d "${pkgdir}/opt/zed-markdown/bin/zed-markdown" \
        | grep -q 'Library rpath: \[\$ORIGIN/\.\./lib\]'; then
        echo 'error: zed-markdown 丢了 $ORIGIN/../lib 的 RPATH，启动会找不到 lib/' >&2
        return 1
    fi

    ln -s /opt/zed-markdown/bin/zed-markdown "${pkgdir}/usr/bin/zed-markdown"

    install -Dm644 "${_app}/share/applications/org.zed-markdown.ZedMarkdown.desktop" \
        "${pkgdir}/usr/share/applications/org.zed-markdown.ZedMarkdown.desktop"

    local _size
    for _size in 512x512 1024x1024; do
        install -Dm644 "${_app}/share/icons/hicolor/${_size}/apps/zed-markdown.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/zed-markdown.png"
    done

    install -Dm644 "${_app}/licenses.md" \
        "${pkgdir}/usr/share/licenses/${pkgname}/licenses.md"

    # desktop 里的 TryExec/Exec/Icon 都是命令名，靠 /usr/bin 与 hicolor 解析。
    for _key in 'TryExec=zed-markdown' 'Exec=zed-markdown %F' 'Icon=zed-markdown' \
        'StartupWMClass=org.zed-markdown.ZedMarkdown'; do
        if ! grep -qx "${_key}" \
            "${pkgdir}/usr/share/applications/org.zed-markdown.ZedMarkdown.desktop"; then
            echo "error: desktop 缺少 ${_key}" >&2
            return 1
        fi
    done
}
