# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hyphy
pkgver=2.5.103
pkgrel=1
pkgdesc="Hypothesis testing on genetic sequences using phylogenies"
arch=('x86_64' 'aarch64')
url="https://github.com/veg/hyphy"
license=('MIT')
depends=('cblas' 'curl' 'gcc-libs' 'glibc' 'zlib')
makedepends=('cmake')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('e3602aa3add7f4d88c18038828bc49080a749dd377f9d41c92933fbf07d846c2')

prepare() {
  cd "${pkgname}-${pkgver}"
  sed -i 's/-D_FORTIFY_SOURCE=2;//' CMakeLists.txt
}

build() {
  local _opts=(
    -B build
    -S "${pkgname}-${pkgver}"
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX=/usr
    -DBLAS_LIBRARIES=/usr/lib/libcblas.so
    -DCMAKE_DISABLE_FIND_PACKAGE_MPI=ON
  )
  # The build machine's AVX support must not decide what the package requires.
  if [[ $CARCH == x86_64 ]]; then
    _opts+=(-DNOAVX=ON -DNOAVX2=ON -DNOSSE4=ON)
  fi
  cmake "${_opts[@]}"
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  cd "${pkgname}-${pkgver}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
