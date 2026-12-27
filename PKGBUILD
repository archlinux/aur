# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>
# Contributor: Carlos Aznarán <caznaranl@uni.pe>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Doron Behar <doron.behar@gmail.com>

_name=libCEED
pkgname=libceed-cuda
pkgver=1.1.2
pkgrel=1
pkgdesc="Code for Efficient Extensible Discretizations (with CUDA)"
arch=('x86_64')
url="https://github.com/CEED/$_name"
license=('BSD-2-Clause')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'libxsmm'
         'cuda'
         'magma-cuda'
         'cutlass-headers')
makedepends=('gcc-fortran'
             'valgrind')
provides=("libceed=$pkgver"
          'libceed.so')
conflicts=('libceed')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2f749e03f8a5cff04585a5d7a387628b138db63d7991736c9078069b6676cfeb')

build() {
  cd "$_name-$pkgver"
  local _make_options=(prefix=/usr
                       OPENMP=1
                       "OPT=-O2 -march=x86-64 -mtune=generic -ffp-contract=fast -fopenmp-simd"
                       XSMM_DIR=/usr
                       CUDA_DIR=/opt/cuda
                       MAGMA_DIR=/opt/cuda/targets/x86_64-linux
                       CUTLASS_DIR=/usr
                       "CFLAGS=$CFLAGS -ffp-contract=fast -fPIC -std=c11 -MMD -MP"
                       "CXXFLAGS=$CXXFLAGS -ffp-contract=fast -fPIC -std=c++11 -MMD -MP"
                       "FFLAGS=$FFLAGS -ffp-contract=fast -fPIC -cpp -MMD -MP")
  make configure "${_make_options[@]}"
  make
}

package() {
  cd "$_name-$pkgver"
  make DESTDIR="$pkgdir" prefix=/usr install
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
