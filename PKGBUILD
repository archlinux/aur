# Contributor: LaserEyess lasereyess@lasereyess.net

pkgname=tarpyt
_pkgname=TarPyt
pkgver=26.12
pkgrel=1
pkgdesc='A Python ssh/http/smtp/etc. tarpit'
arch=('any')
url='https://github.com/LaserEyess/TarPyt'
license=('GPL-3.0-or-later')
depends=('libsystemd' 'python')
makedepends=('git' 'meson')
provides=('tarpyt')
conflicts=('tarpyt')
source=("tarpyt-${pkgver}.tar.gz::https://github.com/LaserEyess/TarPyt/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('6ff641948e18b74b003afcc1b1fb9b9ec766ba80bddd2b3bb15164fdd40ea7affd38fed7537f5e56bbd90111c44efc7a0274644d4a3c6fc6cfcb66b83ffb5cf1')

prepare() {
  meson setup build "${_pkgname}-${pkgver}" --prefix=/usr
}

package() {
  meson install -C build --destdir="$pkgdir"
}
