# Maintainer: AnandRift <https://github.com/Anand-Rift>    Email:- <anand.anandrift@gmail.com>
pkgname=samflash
pkgver=0.1.2
pkgrel=4
pkgdesc="A GUI Samsung flashing tool (odin4 + heimdall)"
arch=('x86_64')
url="https://github.com/Anand-Rift/samflash"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'heimdall')
optdepends=('odin4-cli: Odin mode (AUR)')
makedepends=('cmake')
changelog=CHANGELOG
install=samflash.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d47c0708f7ac6ed5cbf66ead2a38ee4d5e2476495ce49e2e66042df788f3923c')

build() {
  cmake -B build -S "$pkgname-$pkgver" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
