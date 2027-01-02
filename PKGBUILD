# Maintainer: Pairadux

pkgname=lapse-appimage
pkgver=0.10.2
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
sha256sums_x86_64=('14956a024e0f46dd306a9721cf8e740e51501f5fcd00ee3b29503ef3951e7e83')
sha256sums_aarch64=('06832753938a3db8095b3bfd7f8de471f10c3d276a90fbb0f5bb2832ebed6a62')

package() {
    install -Dm755 "${srcdir}/${pkgname}-${pkgver}.AppImage" "${pkgdir}/opt/lapse/lapse.AppImage"
    install -Dm644 "${srcdir}/lapse.desktop" "${pkgdir}/usr/share/applications/lapse.desktop"
    install -Dm644 "${srcdir}/lapse.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/lapse.png"

    install -d "${pkgdir}/usr/bin"
    ln -s /opt/lapse/lapse.AppImage "${pkgdir}/usr/bin/lapse"
}
