# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gyoto
pkgver=2.0.2
pkgrel=1
pkgdesc="General relativity ray tracing for images and spectra around black holes"
arch=('x86_64' 'aarch64')
url="https://gyoto.obspm.fr"
license=('GPL-3.0-or-later')
depends=('boost-libs' 'cfitsio' 'eigen' 'flint' 'gcc-libs' 'glibc' 'openmpi' 'python' 'python-numpy'
         'udunits' 'xerces-c')
makedepends=('boost' 'doxygen' 'python-setuptools' 'swig')
optdepends=('python-av: write videos with the animate module'
            'python-matplotlib: plot results from Python'
            'python-opencv: write videos with the animate module')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/gyoto/Gyoto/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('d7554434b16298cc54a091e760ca356e74f893ad67a2b4b2e93bced5b9283844')

prepare() {
  # Recent SWIG changed SWIG_Python_AppendOutput and no longer maps the Python 2 function names
  sed -i -e 's/SWIG_Python_AppendOutput(/SWIG_AppendOutput(/' \
    -e 's/PyInt_/PyLong_/; s/PyString_Check/PyBytes_Check/' "Gyoto-${pkgver}/python/numpy.i"
}

build() {
  cd "Gyoto-${pkgver}"
  ./git-post-merge
  # the bundled configure falls back to C++11, which current Boost no longer supports
  CXX='g++ -std=gnu++17' ./configure \
    --prefix=/usr \
    --disable-static \
    --enable-release \
    --with-mpi \
    --with-python \
    --without-lorene \
    --without-yorick
  make
}

package() {
  cd "Gyoto-${pkgver}"
  make DESTDIR="${pkgdir}" install
  rmdir "${pkgdir}"/usr/lib/python*/site-packages/Gyoto
  install -Dm644 README.md NEWS BUGS.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 doc/examples/* -t "${pkgdir}/usr/share/doc/${pkgname}/examples"
}
