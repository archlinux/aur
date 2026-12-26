pkgname=openmodelica
pkgver=1.28.0
pkgrel=1
pkgdesc="Open-source Modelica-based modeling and simulation environment"
url="https://www.openmodelica.org"
_giturl="https://github.com/OpenModelica/OpenModelica.git"
license=('OSMC-PL')
arch=('x86_64')
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'libgfortran' 'readline' 'curl' 'blas' 'lapack' 'util-linux-libs' 'libffi' 'zip' 'unzip' 'hdf5' 'zlib' 'minizip' 'expat' 'python-lxml' 'libglvnd' 'qt6-base' 'qt6-httpserver' 'qt6-quick3d' 'qt6-webengine' 'qt6-svg' 'qt6-5compat')
provides=('openmodelica-omc')
makedepends=('gcc-fortran' 'cmake' 'java-environment' 'rust' 'qt6-tools')
options=('!lto')
source=("https://github.com/OpenModelica/OpenModelica/releases/download/v${pkgver}/OpenModelica-v${pkgver}-src-with-submodules.zip")
sha256sums=('9e9246f23cfd45f5085c290a71bee6974183d7b00aa5a9c2dbc0567e59d65647')

prepare() {
  cd "OpenModelica-v${pkgver}"
}

build() {
  cd "OpenModelica-v${pkgver}"
  cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DOM_USE_CCACHE=OFF \
    -DOM_USE_SYSTEM_LIBFFI=ON \
    -DOM_USE_SYSTEM_ZLIB=ON \
    -DOM_USE_SYSTEM_MINIZIP=ON \
    -DOM_USE_SYSTEM_EXPAT=ON \
    -DOM_USE_SYSTEM_QWT=ON \
    -B build .
  cmake --build build
}

package() {
  cd "OpenModelica-v${pkgver}"
  DESTDIR="${pkgdir}" cmake --build build --target install
  rm -r "${pkgdir}"/usr/share/zmq
  rm -r "${pkgdir}"/usr/share/cminpack
  rm -r "${pkgdir}"/usr/include/cminpack-1
  rm -r "${pkgdir}"/usr/share/cmake
  rm -r "${pkgdir}"/usr/include/{FMI*,JM}
  rm -r "${pkgdir}"/home
}
