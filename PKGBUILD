# Maintainer: Pairadux

pkgname=lapse-appimage
pkgver=0.9.1
pkgrel=1
pkgdesc='A spaced repetition flashcard app built with Flutter'
arch=('x86_64' 'aarch64')
url='https://github.com/Pairadux/lapse'
license=('GPL-3.0-or-later')
depends=('fuse2')
provides=('lapse')
conflicts=('lapse')
options=(!strip !debug)
source=("lapse.desktop::https://raw.githubusercontent.com/Pairadux/lapse/v${pkgver}/linux/packaging/co.lapseapp.Lapse.desktop"
        "lapse.png::https://raw.githubusercontent.com/Pairadux/lapse/v${pkgver}/assets/icons/icon-other.png")
source_x86_64=("${pkgname}-${pkgver}.AppImage::https://github.com/Pairadux/lapse/releases/download/v${pkgver}/lapse-${pkgver}-linux-x86_64.AppImage")
source_aarch64=("${pkgname}-${pkgver}.AppImage::https://github.com/Pairadux/lapse/releases/download/v${pkgver}/lapse-${pkgver}-linux-aarch64.AppImage")
noextract=("${pkgname}-${pkgver}.AppImage")
sha256sums=('SKIP'
            'SKIP')
sha256sums_x86_64=('8d8c21a6b13669492161046f8b6817edde70760292109e018ba9e50dde0f2fbd')
sha256sums_aarch64=('370d526ea745f5c30f37a4f22647f5e9c5c9846256e180186890ed2e99aa0ea1')

package() {
    install -Dm755 "${srcdir}/${pkgname}-${pkgver}.AppImage" "${pkgdir}/opt/lapse/lapse.AppImage"
    install -Dm644 "${srcdir}/lapse.desktop" "${pkgdir}/usr/share/applications/lapse.desktop"
    install -Dm644 "${srcdir}/lapse.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lapse.png"

    install -d "${pkgdir}/usr/bin"
    ln -s /opt/lapse/lapse.AppImage "${pkgdir}/usr/bin/lapse"
}
