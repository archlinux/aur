pkgname=openmodelica-git
pkgver=r41571.2acf58055b
pkgrel=1
pkgdesc="Open-source Modelica-based modeling and simulation environment (git)"
arch=('x86_64')
url="https://www.openmodelica.org"
license=('OSMC-PL')
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'libgfortran' 'readline' 'curl' 'blas' 'lapack' 'util-linux-libs' 'zip' 'unzip' 'hdf5' 'zlib' 'minizip' 'expat' 'zeromq' 'python-lxml' 'cminpack' 'libglvnd' 'qt6-base' 'qt6-httpserver' 'qt6-quick3d' 'qt6-webengine' 'qt6-svg' 'qt6-5compat' 'qwt')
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
  export CARGO_PROFILE_RELEASE_LTO=false
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
  # the proxy needs a default stable to run because rust-toolchain.toml is absent
  rustup default stable
  cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DOM_USE_CCACHE=OFF \
    -DOM_USE_SYSTEM_CMINPACK=ON \
    -DOM_USE_SYSTEM_ZMQ=ON \
    -DOM_USE_SYSTEM_QWT=ON \
    -DOM_UNITY_BUILD=ON \
    -DRUST_OMC_PROFILE=release \
    -B build .  -B build .
  cmake --build build
}
 
package() {  
  cd $pkgname
  DESTDIR="${pkgdir}" cmake --build build --target install
  rm -r "${pkgdir}"/home
}
