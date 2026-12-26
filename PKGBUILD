pkgname=openmodelica-omc
pkgver=1.28.0
pkgrel=1
pkgdesc="The Open Source Modelica Suite - OpenModelica Compiler"
arch=('x86_64')
url="https://openmodelica.org"
license=('OSMC-PL')
_giturl="https://github.com/OpenModelica/OpenModelica.git"
groups=(openmodelica)
conflicts=(openmodelica)
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'libgfortran' 'readline' 'curl' 'blas' 'lapack' 'util-linux-libs' 'libffi' 'zip' 'unzip' 'hdf5' 'zlib' 'minizip' 'expat' 'python-lxml')
makedepends=('gcc-fortran' 'cmake' 'java-environment' 'rust')
options=('!lto')
source=("https://github.com/OpenModelica/OpenModelica/releases/download/v${pkgver}/OpenModelica-v${pkgver}-src-with-submodules.zip")
sha256sums=('9e9246f23cfd45f5085c290a71bee6974183d7b00aa5a9c2dbc0567e59d65647')

prepare() {
  cd "$srcdir/OpenModelica-v${pkgver}"
}

build() {
  cd "$srcdir/OpenModelica-v${pkgver}"
  cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DOM_USE_CCACHE=OFF \
    -DOM_USE_SYSTEM_LIBFFI=ON \
    -DOM_USE_SYSTEM_ZLIB=ON \
    -DOM_USE_SYSTEM_MINIZIP=ON \
    -DOM_USE_SYSTEM_EXPAT=ON \
    -DOM_ENABLE_GUI_CLIENTS=OFF \
    -B build .
  cmake --build build
}

package() {
  cd "$srcdir/OpenModelica-v${pkgver}"
  DESTDIR="${pkgdir}" cmake --build build --target install
  rm -r "${pkgdir}"/usr/share/zmq
  rm -r "${pkgdir}"/usr/share/cminpack
  rm -r "${pkgdir}"/usr/include/cminpack-1
  rm -r "${pkgdir}"/usr/share/cmake
  rm -r "${pkgdir}"/usr/include/{FMI*,JM}
  rm -r "${pkgdir}"/home
}
