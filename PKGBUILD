# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=kokkos-kernels
pkgname=kokkos-kernels-cuda
pkgver=5.3.0
pkgrel=1
pkgdesc="Math kernels (BLAS, sparse, graph, batched) built on Kokkos (with CUDA)"
arch=('x86_64')
url="https://github.com/kokkos/$_name"
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'libgomp'
         'kokkos-cuda'
         'cuda'
         'magma-cuda'
         'blas'
         'lapack'
         'cblas'
         'lapacke'
         'suitesparse'
         'superlu'
         'metis')
makedepends=('cmake'
             'gcc-fortran')
provides=("kokkos-kernels=$pkgver")
conflicts=('kokkos-kernels')
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('c09527d7f255c24ef285c5cf305f1b04c04a8ada2c1fc139bcb772ad27804012')

build() {
  cd "$_name-$pkgver"
  export PATH="/opt/cuda/bin:$PATH"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DCMAKE_CXX_COMPILER=/usr/bin/nvcc_wrapper -DBUILD_SHARED_LIBS=ON -DKokkosKernels_ENABLE_TPL_BLAS=ON -DKokkosKernels_ENABLE_TPL_LAPACK=ON -DKokkosKernels_ENABLE_TPL_CBLAS=ON -DKokkosKernels_ENABLE_TPL_LAPACKE=ON -DKokkosKernels_ENABLE_TPL_CHOLMOD=ON -DCHOLMOD_INCLUDE_DIRS=/usr/include/suitesparse -DKokkosKernels_ENABLE_TPL_SUPERLU=ON -DSUPERLU_INCLUDE_DIRS=/usr/include/superlu -DKokkosKernels_ENABLE_TPL_METIS=ON -DKokkosKernels_ENABLE_TPL_CUBLAS=ON -DKokkosKernels_ENABLE_TPL_CUSPARSE=ON -DKokkosKernels_ENABLE_TPL_CUSOLVER=ON -DKokkosKernels_ENABLE_TPL_MAGMA=ON -DKokkosKernels_MAGMA_ROOT=/opt/cuda/targets/x86_64-linux -DKokkosKernels_INST_FLOAT=ON -DKokkosKernels_INST_COMPLEX_FLOAT=ON -DKokkosKernels_INST_COMPLEX_DOUBLE=ON -DKokkosKernels_INST_OFFSET_SIZE_T=ON -Wno-dev
  cmake --build build
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
