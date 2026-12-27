# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>
# Contributor: Carlos Aznarán <caznaranl@uni.pe>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Doron Behar <doron.behar@gmail.com>

_name=libCEED
_gfx=('gfx906'
      'gfx908'
      'gfx90a'
      'gfx942'
      'gfx950'
      'gfx1030'
      'gfx1100'
      'gfx1101'
      'gfx1103'
      'gfx1151'
      'gfx1152'
      'gfx1201')
pkgname=libceed-rocm
pkgver=1.1.2
pkgrel=1
pkgdesc="Code for Efficient Extensible Discretizations (with ROCm)"
arch=('x86_64')
url="https://github.com/CEED/$_name"
license=('BSD-2-Clause')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'libxsmm'
         'hip-runtime-amd'
         'hipblas'
         'magma-hip')
makedepends=('gcc-fortran'
             'valgrind')
provides=("libceed=$pkgver"
          'libceed.so')
conflicts=('libceed')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2f749e03f8a5cff04585a5d7a387628b138db63d7991736c9078069b6676cfeb')

prepare() {
  cd "$_name-$pkgver"
  # The HIP backends need -lhiprtc since ROCm 7, but the Makefile only adds it when the HIP major version is exactly 7, so it was missing with ROCm 10
  sed -i 's/^  ifeq ($(HIP_MAJOR_VERSION),7)$/  ifeq ($(shell test $(HIP_MAJOR_VERSION) -ge 7 \&\& echo yes),yes)/' Makefile
  # MAGMA is detected as the HIP build by looking for hipblas in nm -g, which finds no symbols in the stripped libmagma.so of magma-hip, so it was taken for a CUDA MAGMA and the /gpu/hip/magma backends were left out; nm -gD reads the dynamic symbols
  sed -i 's/^\(  MAGMA_ARCH=$(shell nm -g\) /\1D /' Makefile
  # HIPCCFLAGS is passed with one --offload-arch per GPU, because HIP_ARCH only takes one; hipcc only builds backends/hip-ref/kernels/hip-ref-vector.hip.cpp, the other HIP kernels are compiled at runtime with hipRTC for the GPU in use
}

build() {
  cd "$_name-$pkgver"
  local _make_options=(prefix=/usr
                       OPENMP=1
                       "OPT=-O2 -march=x86-64 -mtune=generic -ffp-contract=fast -fopenmp-simd"
                       XSMM_DIR=/usr
                       ROCM_DIR=/opt/rocm
                       MAGMA_DIR=/opt/rocm
                       "HIPCCFLAGS=-O2 -march=x86-64 -mtune=generic -ffp-contract=fast -fPIC -munsafe-fp-atomics ${_gfx[*]/#/--offload-arch=}"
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
