# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=kokkos-kernels
pkgver=5.3.1
pkgrel=1
pkgdesc="Math kernels (BLAS, sparse, graph, batched) built on Kokkos"
arch=('x86_64')
url="https://github.com/kokkos/$pkgname"
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'libgomp'
         'kokkos'
         'blas'
         'lapack'
         'cblas'
         'lapacke'
         'suitesparse'
         'superlu'
         'metis')
makedepends=('cmake'
             'gcc-fortran')
checkdepends=('gtest')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('7812c9923fd3b010c2a8571b7830ebc7638c935c6df8fe7fe53784e1afa515ce')

prepare() {
  cd "$pkgname-$pkgver"
  # Remove the bundled googletest to use the gtest package
  rm -r tpls/gtest
  sed -i '/set(GTEST_SOURCE_DIR/,/target_compile_features(kokkoskernels_gtest/c\    find_package(GTest REQUIRED)' CMakeLists.txt
  sed -i 's/TESTONLYLIBS kokkoskernels_gtest/TESTONLYLIBS GTest::gtest/' cmake/kokkoskernels_tribits.cmake
  sed -i 's|#include "../tpls/gtest/gtest/gtest.h"|#include <gtest/gtest.h>|' test_common/KokkosKernels_TestUtils.hpp
  # Build the test executables without debug info to fit the batched dense tests in memory
  sed -i 's/"\$<\${_debug_cfgs}:\$<\$<COMPILE_LANGUAGE:CXX>:-g1>>"/"$<$<COMPILE_LANGUAGE:CXX>:-g0>"/' cmake/kokkoskernels_tribits.cmake
}

build() {
  cd "$pkgname-$pkgver"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DBUILD_SHARED_LIBS=ON -DKokkosKernels_ENABLE_TPL_BLAS=ON -DKokkosKernels_ENABLE_TPL_LAPACK=ON -DKokkosKernels_ENABLE_TPL_CBLAS=ON -DKokkosKernels_ENABLE_TPL_LAPACKE=ON -DKokkosKernels_ENABLE_TPL_CHOLMOD=ON -DCHOLMOD_INCLUDE_DIRS=/usr/include/suitesparse -DKokkosKernels_ENABLE_TPL_SUPERLU=ON -DSUPERLU_INCLUDE_DIRS=/usr/include/superlu -DKokkosKernels_ENABLE_TPL_METIS=ON -DKokkosKernels_INST_FLOAT=ON -DKokkosKernels_INST_COMPLEX_FLOAT=ON -DKokkosKernels_INST_COMPLEX_DOUBLE=ON -DKokkosKernels_INST_OFFSET_SIZE_T=ON -DKokkosKernels_ENABLE_TESTS=ON -DKokkosKernels_TEST_SLIM_DEBUG_INFO=ON -Wno-dev
  cmake --build build --target kokkoskernels
  cmake --build build --target KokkosKernels_batched_dla_serial
  cmake --build build --target KokkosKernels_batched_dla_openmp
  cmake --build build --parallel 2
}

check() {
  cd "$pkgname-$pkgver"
  ctest --test-dir build --output-on-failure
}

package() {
  cd "$pkgname-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
