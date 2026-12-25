# Maintainer: gilcu3
# Contributor: gilcu3

_pkgname=flatter
pkgname=${_pkgname}-git
pkgver=r21.d2b8026
pkgrel=2
epoch=2
pkgdesc="flatter is a library for performing (f)ast (lat)tice (r)eduction of integer lattice bases"
arch=('x86_64')
url='https://github.com/keeganryan/flatter'
license=('GPL3')
depends=('eigen' 'gmp' 'fplll' 'libgcc' 'libgomp' 'libstdc++' 'mpfr' 'glibc' 'lapack' 'openmp')
optdepends=('intel-oneapi-mkl')
makedepends=('git' 'cmake')
provides=('flatter')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  ( set -o pipefail
    git describe --long --abbrev=7 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

prepare() {
  # Upstream pins Eigen 3.x, which CMake treats as incompatible with Eigen 5
  sed -i 's/find_package(Eigen3 3.3 /find_package(Eigen3 /' \
    "$_pkgname/src/problems/qr_factorization/CMakeLists.txt"
}

build() {
  cmake -B build -S "$_pkgname" -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX='/usr'  -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake  --install build
}
