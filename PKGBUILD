# Maintainer: Mike Sampson <mike at sambodata dot com>
# Contributor: Lawrence Lee <valheru at facticius dot net>

_name=gle
pkgname="${_name}-te"
pkgver=3.1.2
pkgrel=1
pkgdesc="A library of C functions that draw extruded surfaces, including surfaces of revolution, sweeps, tubes, polycones, polycylinders and helicoids."
arch=('i686' 'x86_64')
url="http://www.linas.org/${_name}/index.html"
license=('GPL-2.0-only OR (LicenseRef-IBM-sample AND Artistic-1.0)')
depends=('libgl' 'libxmu' 'freeglut' 'glu' 'libxt' 'libxi')
makedepends=('git' 'gcc' 'glut')
options=(!libtool)

source=("${_name}::git+https://github.com/linas/glextrusion#tag=gle-${pkgver}")
sha256sums=('425a3b049921a3834b30b2a7fe7b161afabac0eb7067a5ae3b5ade7672060f9b')

prepare() {
  cd "${srcdir}/${_name}"
  autoreconf -fiv
  ./configure --prefix=/usr --mandir=/usr/share
}

build() {
  cd "${srcdir}/${_name}"
  make
}

package() {
  cd "${srcdir}/${_name}"
  make -j1 DESTDIR="$pkgdir" install

  # Licenses
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 src/COPYING.src "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ibm"
}

# vim:set ts=2 sw=2 et:
