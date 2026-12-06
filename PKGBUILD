# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=kokkos-kernels
pkgname=kokkos-kernels-sycl
pkgver=5.3.0
pkgrel=1
pkgdesc="Math kernels (BLAS, sparse, graph, batched) built on Kokkos (with SYCL)"
arch=('x86_64')
url="https://github.com/kokkos/$_name"
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'kokkos-sycl'
         'intel-oneapi-compiler-shared-runtime-libs'
         'intel-oneapi-compiler-dpcpp-cpp-runtime-libs'
         'intel-oneapi-openmp'
         'intel-oneapi-mkl'
         'intel-oneapi-mkl-sycl'
         'level-zero-loader'
         'level-zero-headers'
         'suitesparse'
         'superlu'
         'metis')
makedepends=('cmake'
             'gcc-fortran'
             'intel-oneapi-dpcpp-cpp'
             'procps-ng')
provides=("kokkos-kernels=$pkgver")
conflicts=('kokkos-kernels')
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('c09527d7f255c24ef285c5cf305f1b04c04a8ada2c1fc139bcb772ad27804012')

prepare() {
  cd "$_name-$pkgver"
  # Find oneMKL in KokkosKernelsConfig.cmake, since the exported Kokkos::MKL target links MKL::MKL and MKL::MKL_SYCL
  sed -i 's/^include(CMakeFindDependencyMacro)$/&\nfind_dependency(MKL)/' cmake/KokkosKernelsConfig.cmake.in
}

build() {
  cd "$_name-$pkgver"
  source /opt/intel/oneapi/setvars.sh
  mkdir -p "$srcdir/tmp"
  export TMPDIR="$srcdir/tmp"
  export CXXFLAGS+=" -Xsycl-target-frontend -g0 -gz=zlib"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DCMAKE_CXX_COMPILER=icpx -DBUILD_SHARED_LIBS=ON -DKokkosKernels_ENABLE_TPL_MKL=ON -DKokkosKernels_ENABLE_TPL_CHOLMOD=ON -DCHOLMOD_INCLUDE_DIRS=/usr/include/suitesparse -DKokkosKernels_ENABLE_TPL_SUPERLU=ON -DSUPERLU_INCLUDE_DIRS=/usr/include/superlu -DKokkosKernels_ENABLE_TPL_METIS=ON -DKokkosKernels_INST_FLOAT=ON -DKokkosKernels_INST_COMPLEX_FLOAT=ON -DKokkosKernels_INST_COMPLEX_DOUBLE=ON -DKokkosKernels_INST_OFFSET_SIZE_T=ON -Wno-dev
  cmake --build build
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
