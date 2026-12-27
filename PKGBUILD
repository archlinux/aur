# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>
# Contributor: Carlos Aznarán <caznaranl@uni.pe>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Doron Behar <doron.behar@gmail.com>

_name=libCEED
pkgname=libceed-sycl
pkgver=1.1.2
pkgrel=1
pkgdesc="Code for Efficient Extensible Discretizations (with SYCL)"
arch=('x86_64')
url="https://github.com/CEED/$_name"
license=('BSD-2-Clause')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'libxsmm'
         'level-zero-loader'
         'intel-oneapi-compiler-shared-runtime-libs'
         'intel-oneapi-compiler-dpcpp-cpp-runtime-libs')
makedepends=('gcc-fortran'
             'intel-oneapi-dpcpp-cpp'
             'procps-ng'
             'level-zero-headers'
             'valgrind')
provides=("libceed=$pkgver"
          'libceed.so')
conflicts=('libceed')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2f749e03f8a5cff04585a5d7a387628b138db63d7991736c9078069b6676cfeb')

prepare() {
  cd "$_name-$pkgver"
  # The SYCL shared basis still calls CeedBasisGetCollocatedGrad(), which libCEED renamed to CeedBasisGetCollocatedGrad1D() as the CUDA and HIP shared bases call it
  sed -i 's/CeedBasisGetCollocatedGrad(basis,/CeedBasisGetCollocatedGrad1D(basis,/' backends/sycl-shared/ceed-sycl-shared-basis.sycl.cpp
  # SYCLCXX=icpx and SYCL_FLAG are passed to make because the Makefile only adds -fsycl for the oneAPI C compiler and compiles the SYCL backends with $(CXX) by default, while the C and Fortran parts are built with gcc like libceed
  # -ffat-lto-objects is added because libceed.so is linked by icpx, which can't read the slim LTO objects gcc writes with makepkg's -flto=auto and would leave out all of libCEED's C code
  # setvars.sh is sourced with --force in package() because makepkg runs package() in the environment of build(), where setvars.sh refuses to run again and returns an error; make install relinks libceed.so with icpx
}

build() {
  cd "$_name-$pkgver"
  source /opt/intel/oneapi/setvars.sh
  local _make_options=(prefix=/usr
                       OPENMP=1
                       "OPT=-O2 -march=x86-64 -mtune=generic -ffp-contract=fast -fopenmp-simd"
                       XSMM_DIR=/usr
                       "SYCL_DIR=$CMPLR_ROOT"
                       "CFLAGS=$CFLAGS -ffat-lto-objects -ffp-contract=fast -fPIC -std=c11 -MMD -MP"
                       "CXXFLAGS=$CXXFLAGS -ffat-lto-objects -ffp-contract=fast -fPIC -std=c++11 -MMD -MP"
                       "FFLAGS=$FFLAGS -ffat-lto-objects -ffp-contract=fast -fPIC -cpp -MMD -MP")
  make configure "${_make_options[@]}"
  make SYCLCXX=icpx SYCL_FLAG="-fsycl -fno-sycl-id-queries-fit-in-int"
}

package() {
  cd "$_name-$pkgver"
  source /opt/intel/oneapi/setvars.sh --force
  make DESTDIR="$pkgdir" prefix=/usr SYCLCXX=icpx SYCL_FLAG="-fsycl -fno-sycl-id-queries-fit-in-int" install
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
