pkgname=openmodelica-git
pkgver=r41008.451e9faade
pkgrel=1
pkgdesc="Open-source Modelica-based modeling and simulation environment (git)"
arch=('x86_64')
url="https://www.openmodelica.org"
license=('OSMC-PL')
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'libgfortran' 'readline' 'curl' 'blas' 'lapack' 'util-linux-libs' 'libffi' 'zip' 'unzip' 'hdf5' 'zlib' 'minizip' 'expat' 'python-lxml' 'libglvnd' 'qt6-base' 'qt6-httpserver' 'qt6-quick3d' 'qt6-webengine' 'qt6-svg' 'qt6-5compat')
makedepends=('gcc-fortran' 'cmake' 'java-environment' 'rust' 'qt6-tools' 'git' 'clang' 'lld' 'wasi-compiler-rt')
provides=('openmodelica' 'openmodelica-omc')
conflicts=('openmodelica')
options=('!lto')
_giturl=https://github.com/OpenModelica/OpenModelica.git
source=("${pkgname}::git+${_giturl}")
sha256sums=('SKIP')

prepare() {
  cd $pkgname
  git remote set-url origin ${_giturl}
  git submodule update --force --init --recursive
}

pkgver() {
  cd $pkgname
  # git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}
 
build() {
  cd $pkgname
  # The omc Rust workspace needs the pinned nightly toolchain
  export RUSTUP_HOME="$srcdir/rustup-home"
  export CARGO_HOME="$srcdir/cargo-home"
  export RUSTUP_AUTO_SELF_UPDATE=disable
  export RUSTUP_INIT_SKIP_PATH_CHECK=yes
  export PATH="$CARGO_HOME/bin:$PATH"
  if [ ! -x "$CARGO_HOME/bin/cargo" ]; then
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs \
      | sh -s -- -y --no-modify-path --profile minimal --default-toolchain none
  fi
  # the proxy needs a default stable to run because rust-toolchain.toml is absent
  rustup default stable
  cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DOM_USE_CCACHE=OFF \
    -DOM_USE_SYSTEM_LIBFFI=ON \
    -DOM_USE_SYSTEM_ZLIB=ON \
    -DOM_USE_SYSTEM_MINIZIP=ON \
    -DOM_USE_SYSTEM_EXPAT=ON \
    -DOM_USE_SYSTEM_QWT=ON \
    -DOM_UNITY_BUILD=ON \
    -B build .  -B build .
  cmake --build build
}
 
package() {  
  cd $pkgname
  DESTDIR="${pkgdir}" cmake --build build --target install
  rm -rf "${pkgdir}"/usr/share/zmq
  rm -rf "${pkgdir}"/usr/share/cminpack
  rm -rf "${pkgdir}"/usr/include/cminpack-1
  rm -rf "${pkgdir}"/usr/share/cmake
  rm -r "${pkgdir}"/usr/include/{FMI*,JM}
  rm -r "${pkgdir}"/home
}
