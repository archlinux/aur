# Maintainer: koofte <mertecmn@gmail.com>
pkgname=tracktion-download-manager-bin
pkgver=1.5.3
pkgrel=1
arch=('x86_64')
pkgdesc="Tracktion download manager"
depends=('glibc' 'curl' 'alsa-lib' 'freetype2' 'libgcc' 'xorg-xprop')
license=('LicenseRef-proprietary')
source=('https://downloads.tracktion.com/download-mgr/153/tracktion_download_manager_v1.5.3.deb')
sha256sums=('577b8480c9d33a8b5cc213c61e9c3ff90a6e6a0a00efa0cbe7f4c2ec4f99cfa7')
options=('!strip' '!debug')
url="https://www.tracktion.com"
provides=('tracktion-download-manager')
conflicts=('tracktion-download-manager')


prepare() {
  bsdtar -xf "${srcdir}/data.tar.xz" -C "${srcdir}"
}

package() {
  install -Dm755 "${srcdir}/usr/bin/tracktion-download-manager" "${pkgdir}/usr/bin/tracktion-download-manager"
  install -Dm644 "${srcdir}/usr/share/applications/tracktion-download-manager.desktop" "${pkgdir}/usr/share/applications/tracktion-download-manager.desktop"
  install -Dm644 "${srcdir}/usr/share/pixmaps/tracktion-download-manager.png" "${pkgdir}/usr/share/pixmaps/tracktion-download-manager.png"
  install -Dm644 "${srcdir}/usr/share/doc/tracktion-download-manager/copyright" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
