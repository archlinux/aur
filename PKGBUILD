# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=paq8px
pkgver=218
pkgrel=1
pkgdesc="Lossless data compressor achieving high compression ratios"
arch=('x86_64')
url="https://github.com/hxim/paq8px"
license=('GPL-2.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('cmake')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/hxim/paq8px/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2e1d04c01fc4fc3a068caf3920608d91ac0681ac48dd3930357ef1601f18c821')

latestver() {
  gh api repos/hxim/paq8px/releases/latest --jq '.tag_name' | sed 's/^v//'
}

build() {
  cmake -B build -S "${pkgname}-${pkgver}" \
    -DCMAKE_BUILD_TYPE=Release \
    -DNDEBUG=ON \
    -DNATIVECPU=OFF
  cmake --build build
}

package() {
  install -Dm755 build/paq8px "${pkgdir}/usr/bin/paq8px"
}
