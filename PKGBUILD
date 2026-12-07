# Maintainer: Quirky1869 <quirky1869@users.noreply.github.com>
pkgname=glideftp-bin
pkgver=1.8.0
pkgrel=1
pkgdesc="Desktop FTP/SFTP client"
arch=('x86_64')
url="https://github.com/Quirky1869/GlideFTP"
license=('MIT')
depends=('webkit2gtk-4.1')
provides=('glideftp')
conflicts=('glideftp')

# The Linux archive contains: GlideFTP (binary), glideftp.desktop, glideftp.png, README.md
source_x86_64=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/Quirky1869/GlideFTP/releases/download/v${pkgver}/GlideFTP-Linux-v${pkgver}.tar.gz"
)
sha256sums_x86_64=('46c90bf5bc89209314c047a1535e0d25610ba998add0e5df40b96d8ddcde0e25')

package() {
    install -Dm755 "${srcdir}/GlideFTP"           "${pkgdir}/usr/bin/glideftp"
    install -Dm644 "${srcdir}/glideftp.desktop"   "${pkgdir}/usr/share/applications/glideftp.desktop"
    install -Dm644 "${srcdir}/glideftp.png"       "${pkgdir}/usr/share/icons/hicolor/256x256/apps/glideftp.png"
}
