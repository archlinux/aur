# Maintainer: Pairadux

pkgname=lapse-appimage
pkgver=0.10.1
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
sha256sums_x86_64=('76f0776593d28dd4b6df41eb5094f4f39c9d069881df6ff79f45fafc70effaec')
sha256sums_aarch64=('2b087898b9509cf454fd7433107d22f2c555cc023403fde38f5d0f611c6257c7')

package() {
    install -Dm755 "${srcdir}/${pkgname}-${pkgver}.AppImage" "${pkgdir}/opt/lapse/lapse.AppImage"
    install -Dm644 "${srcdir}/lapse.desktop" "${pkgdir}/usr/share/applications/lapse.desktop"
    install -Dm644 "${srcdir}/lapse.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lapse.png"

    install -d "${pkgdir}/usr/bin"
    ln -s /opt/lapse/lapse.AppImage "${pkgdir}/usr/bin/lapse"
}
