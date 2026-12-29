# Contributor: David Vachulka <archdvx@dxsolutions.org>

pkgname=dxfaktura
pkgver=1.10.0
pkgrel=1
pkgdesc="Program pro fakturaci (for czech invoicing)"
arch=('x86_64')
url="https://dxfaktura.dxsolutions.org"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-tools' 'qt6-translations' 'openssl' 'curl' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja')
source=(https://files.dxsolutions.org/$pkgname-$pkgver.tar.gz)
sha256sums=('a31585463970a95164b4367c0d9f123552a936df4463314d732539fd3be62b35')

build() {
  cmake -S $pkgname-$pkgver -B build -G Ninja -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX='/usr' -DCMAKE_SKIP_INSTALL_RPATH=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
