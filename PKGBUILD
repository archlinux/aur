# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
# Contributor: Marcin Mielniczuk <marmistrz dot dev at zoho dot eu>
_backend=openmpi
pkgname=ampi-${_backend}
pkgver=8.1.3
pkgrel=1
pkgdesc="Adaptive Message Passing Interface, OpenMPI backend"
arch=(x86_64)
license=(Apache-2.0)
url="http://charm.cs.uiuc.edu/research/ampi"
depends=(openmpi)
makedepends=(gcc-fortran)
source=(charm-${pkgver}.tar.gz::https://github.com/UIUC-PPL/charm/archive/v${pkgver}.tar.gz)
sha512sums=('80482c3e0028b30e6459b94a36cc937827ea57660d2aba82a22b516b11382fc1f040cf4b42b8358b6565b77150a9dd8a7345ec966b416e04331f39b75dbfdcce')

build() {
  cd charm-${pkgver}
  ./buildold AMPI mpi-linux-$CARCH --with-production -Wno-implicit-int
}

package() {
  cd charm-${pkgver}
  make -C tmp install DESTDIR="${pkgdir}/opt/ampi-${_backend}"
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
