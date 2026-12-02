# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>
# Contributor: Felix Yan <felixonmars@archlinux.org>

pkgname=qt5-nemo-qml-plugin-configuration
pkgver=0.2.11
pkgrel=1
pkgdesc="Configuration plugin for Nemo Mobile (Qt5 version)"
arch=('x86_64')
url="https://github.com/sailfishos/nemo-qml-plugin-configuration"
license=('BSD-3-Clause')
depends=('qt5-mlite' 'qt5-declarative')
makedepends=('git')
source=("git+https://github.com/sailfishos/nemo-qml-plugin-configuration.git#tag=$pkgver")
sha512sums=('883415f751e688ed29c8fb04dec1d328ce5acaa14d6b7be440672261c100892a24b40daecb298065ea574760b423487a8d103d946fb1c24bd792d078065cfcef')

build() {
  cd nemo-qml-plugin-configuration
  qmake-qt5
  make
}

package() {
  cd nemo-qml-plugin-configuration
  make INSTALL_ROOT="$pkgdir" install

  # tests/tests.pro hardcodes /opt/tests/nemo-qml-plugin-configuration-qt5
  # regardless of actual Qt version, colliding with the official (Qt6) package
  rm -rf "$pkgdir"/opt

  install -Dm644 LICENSE.BSD -t "$pkgdir"/usr/share/licenses/$pkgname/
}
