pkgname=openmodelica
pkgver=1.28.0
_pkgver=${pkgver}-dev.beta.2
pkgrel=1
pkgdesc="Open-source Modelica-based modeling and simulation environment"
url="https://www.openmodelica.org"
_giturl="https://github.com/OpenModelica/OpenModelica.git"
license=('OSMC-PL')
arch=('x86_64')
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'libgfortran' 'readline' 'curl' 'blas' 'lapack' 'util-linux-libs' 'boost-libs' 'libffi' 'libglvnd' 'icu' 'openscenegraph' 'qt6-base' 'qt6-httpserver' 'qt6-webengine' 'qt6-svg' 'qt6-5compat' 'qt6-quick3d' 'zip' 'python-lxml')
provides=('openmodelica-omc')
makedepends=('gcc-fortran' 'cmake' 'boost' 'java-environment' 'qt6-tools' 'rust')
options=('!lto')
source=("https://github.com/OpenModelica/OpenModelica/releases/download/v${_pkgver}/OpenModelica-v${_pkgver}-src-with-submodules.zip")
sha256sums=('5f997a39f6d9a694c7ad9e47b7197d5b48a2148d7e3fbfbce3d4d81cdf1c5bcc')

prepare() {
  cd "OpenModelica-v${_pkgver}"
  curl -L https://github.com/OpenModelica/OpenModelica/pull/18666.patch | patch -p1
}

build() {
  cd "OpenModelica-v${_pkgver}"
  cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr -DOM_USE_CCACHE=OFF -DOM_USE_SYSTEM_LIBFFI=ON -B build .
  cmake --build build
}

package() {
  cd "OpenModelica-v${_pkgver}"
  DESTDIR="${pkgdir}" cmake --build build --target install
  rm -rf "${pkgdir}"/usr/share/zmq
  rm -rf "${pkgdir}"/usr/share/cminpack
  rm -rf "${pkgdir}"/usr/include/cminpack-1
  rm -rf "${pkgdir}"/usr/share/cmake
  rm -r "${pkgdir}"/usr/include/{FMI*,JM}
  rm -r "${pkgdir}"/home
}
