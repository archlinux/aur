# Maintainer:
# Contributor: Andrew Sun <adsun701 at gmail dot com>
# Contributor: Paulo Castro <p dot oliveira dot castro at gmail dot com>

pkgname=nest
pkgver=3.11
pkgrel=1
pkgdesc="Simulator for spiking neural network models"
arch=('x86_64')
url="https://www.nest-simulator.org"
license=('GPL-2.0-or-later')
depends=('bash'
         'cblas'
         'glibc'
         'gsl'
         'hdf5'
         'ipython'
         'libgcc'
         'libgomp'
         'libstdc++'
         'libtool'
         'ncurses'
         'openmpi'
         'python'
         'python-docopt'
         'python-flask'
         'python-flask-cors'
         'python-h5py'
         'python-matplotlib'
         'python-mpi4py'
         'python-numpy'
         'python-pandas'
         'python-pydot'
         'python-scipy'
         'readline')
makedepends=('boost' 'cmake' 'cython')
options=('!docs')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/nest/nest-simulator/archive/v${pkgver}.tar.gz")
sha256sums=('1124dd5cbbfb4c4523f73530131f66893d95a68321792ba2183de2d329bdcd61')

build() {
    local cmake_options=(
        -B build
        -S "${pkgname}-simulator-${pkgver}"
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
        -D with-boost=ON
        -D with-gsl=ON
        -D with-hdf5=ON
        -D with-mpi=ON
    )
    cmake "${cmake_options[@]}"
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
    rm -r "${pkgdir}/usr/bin/run_all_cpptests" "${pkgdir}/usr/share/nest/testsuite"
}
