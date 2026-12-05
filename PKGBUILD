# Contributor: Lex Black <autumn-wind at web dot de>

pkgname=zxcvbn-c
pkgver=2.7
pkgrel=1
pkgdesc="C/C++ version of the zxcvbn password strength estimator"
arch=('x86_64')
url="https://github.com/tsyrogit/zxcvbn-c"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
source=(${pkgname}-${pkgver}.tar.gz::https://github.com/tsyrogit/zxcvbn-c/archive/refs/tags/v${pkgver}.tar.gz)
b2sums=('3302e797aa1c90e0cfb5771951417952de874cff50e4bf8d2a903beb5af4e85cda996fad28145f72fd9cb6a80d9564e0f89fcb076348ae13232f7a53fcf65f4c')


build() {
  cd "${pkgname}-${pkgver}"
  make PREFIX="/usr" LIBDIR="/usr/lib"
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}/" PREFIX="/usr" LIBDIR="/usr/lib" install

  install -Dm644 LICENSE.txt -t "${pkgdir}"/usr/share/licenses/${pkgname}
}
