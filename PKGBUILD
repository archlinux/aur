# Maintainer:
# Contributor: Chiwan Park <chiwanpark@hotmail.com>

pkgname=mendeley-reference-manager
pkgver=2.153.0
pkgrel=1
pkgdesc="Mendeley Reference Manager"
arch=('x86_64')
url="https://www.mendeley.com/download-reference-manager"
license=('LicenseRef-Mendeley')
depends=('alsa-lib'
         'at-spi2-core'
         'bash'
         'cairo'
         'dbus'
         'expat'
         'glib2'
         'glibc'
         'gtk3'
         'hicolor-icon-theme'
         'libcups'
         'libgcc'
         'libstdc++'
         'libx11'
         'libxcb'
         'libxcomposite'
         'libxdamage'
         'libxext'
         'libxfixes'
         'libxkbcommon'
         'libxrandr'
         'mesa'
         'nspr'
         'nss'
         'pango'
         'systemd-libs')
options=('!strip')
source=("https://static.mendeley.com/bin/desktop/${pkgname}-${pkgver}-x86_64.AppImage")
sha256sums=('2696fb6cd2c310285ae9a38742d26ea934e53a276288468a9ed9bf4d70949e16')

prepare() {
    chmod +x "${pkgname}-${pkgver}-${CARCH}.AppImage"
    "./${pkgname}-${pkgver}-${CARCH}.AppImage" --appimage-extract &>/dev/null
    sed -i "s|Exec=AppRun|Exec=/usr/bin/${pkgname}|g" "squashfs-root/${pkgname}.desktop"
    rm -r squashfs-root/{usr/lib,"${pkgname}.png"}
    find squashfs-root -type d -exec chmod 755 {} +
}

package() {
    mv squashfs-root/usr "${pkgdir}"
    install -d "${pkgdir}/usr/bin" "${pkgdir}/usr/lib/${pkgname}" "${pkgdir}/usr/share/applications"
    mv squashfs-root/* "${pkgdir}/usr/lib/${pkgname}"
    mv "${pkgdir}/usr/lib/${pkgname}/${pkgname}.desktop" "${pkgdir}/usr/share/applications"
    ln -s "/usr/lib/${pkgname}/${pkgname}" -t "${pkgdir}/usr/bin"
}
