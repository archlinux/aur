# Maintainer: artillerymans

pkgname=ziniao-arch
pkgver=6.25.3.3
pkgrel=1
pkgdesc='紫鸟浏览器，跨境电商多账号安全管理浏览器'
arch=('x86_64')
url='https://www.ziniao.com/'
license=('custom:MIT')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils'
         'at-spi2-core' 'util-linux-libs' 'libsecret')
optdepends=('libayatana-appindicator: system tray support')
options=('!strip')
_debname='ziniao_x64_6.25.3.3_production.deb'
source=("${_debname}::https://cdn-superbrowser-web.ziniao.com/v6/${_debname}")
sha256sums=('4ff0e3e2a3983c1747dbd703a1d9d6b96fc97b20eb6fb1ca2da186c0dd2873e5')

package() {
    bsdtar --no-same-owner -xf "${srcdir}/data.tar.xz" -C "${pkgdir}"

    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/ziniao" <<'EOF_LAUNCHER'
#!/bin/sh
exec /opt/ziniao/ziniaobrowser "$@"
EOF_LAUNCHER

    install -Dm644 "${pkgdir}/usr/share/icons/hicolor/0x0/apps/ziniaobrowser.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/ziniaobrowser.png"
    rm -f "${pkgdir}/usr/share/icons/hicolor/0x0/apps/ziniaobrowser.png"

    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/ziniao.desktop" <<'EOF_DESKTOP'
[Desktop Entry]
Name=紫鸟
Comment=跨境电商多账号安全管理浏览器
Exec=ziniao %U
Icon=ziniaobrowser
Terminal=false
Type=Application
StartupWMClass=ziniao
StartupNotify=true
MimeType=x-scheme-handler/superbrowser;x-scheme-handler/superbrowserv6;
Categories=Office;
EOF_DESKTOP
    rm -f "${pkgdir}/usr/share/applications/ziniaobrowser.desktop"

    install -Dm644 "${startdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    chmod 4755 "${pkgdir}/opt/ziniao/chrome-sandbox"
    chmod 4755 "${pkgdir}/opt/ziniao/resources/app.asar.unpacked/envkit/chrome-sandbox"
}
