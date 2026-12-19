# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=fxdiv
pkgver=0.0.20240414.g63058ef
pkgrel=1
pkgdesc='Integer division by a constant using fixed-point multiplication'
arch=(any)
url=https://github.com/Maratyszcza/FXDiv
license=(MIT)
checkdepends=(gtest)
source=('fxdiv-0.0.20240414.g63058ef.tar.gz::https://github.com/Maratyszcza/FXDiv/archive/63058eff77e11aa15bf531df5dd34395ec3017c8.tar.gz')
sha256sums=(ec74d882a0a47cfd9c0f95bc4fae9901a4ade802a96a3b76e02671bb7340a4c5)

prepare() {
  mv FXdiv-63058eff77e11aa15bf531df5dd34395ec3017c8 source
}

check() {
  for unit in source/test/*.cc; do
    c++ $CXXFLAGS -Isource/include "$unit" $LDFLAGS -lgtest_main -lgtest -pthread -o run-test
    ./run-test
  done
}

package() {
  install -Dm644 source/include/fxdiv.h "$pkgdir/usr/include/fxdiv.h"
  install -Dm644 source/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
