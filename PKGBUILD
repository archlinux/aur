# Maintainer: Rishay Raghav <rishay.raghav00@gmail.com>
# Based on PKGBUILD provided by Vincent Dahmen <wahrwolf@archlinux.org>
pkgname=calibre-plugin-crosspoint-git
pkgver=0.2.10
pkgrel=1
conflicts=('calibre-plugin-crosspoint')
pkgdesc="Calibre Plugin to Sync CrossPoint Devices with Library- Calibre Plugin"
arch=('any')
url="https://github.com/crosspoint-reader/calibre-plugins/"
license=('MIT')
depends=('calibre>=2.0.0')
source=("https://github.com/crosspoint-reader/calibre-plugins/releases/download/v${pkgver}/crosspoint_reader-v${pkgver}.zip")
noextract=("crosspoint-${pkgver}.zip")
sha256sums=('6e5588d71fbcbb1300691fb56c6b108a3f29ab59feb34b85b4e3f0e8021a7fb7')
package() {
	install -m644 -D "${srcdir}/crosspoint_reader-v${pkgver}.zip" "${pkgdir}/usr/share/calibre/system-plugins/crosspoint-${pkgver}.zip"
}

