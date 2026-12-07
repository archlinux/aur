# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=compadre
pkgver=1.7.8
pkgrel=1
pkgdesc="Performance portable toolkit for Generalized Moving Least Squares (GMLS) particle discretization and remap, with Python interface"
arch=('x86_64')
url="https://github.com/sandialabs/$pkgname"
license=('BSD-2-Clause')
depends=('python'
         'python-numpy'
         'glibc'
         'libgcc'
         'libstdc++'
         'libgomp'
         'kokkos'
         'kokkos-kernels'
         'openmpi'
         'nanoflann')
makedepends=('cmake'
             'nanobind')
checkdepends=('gtest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('498b7655ef2c121ad8913d1e24c66fbe460abe41184fa4e7ac0dc3805fc3d7e0')

prepare() {
  cd "$pkgname-$pkgver"
  # Remove the bundled Kokkos and Kokkos Kernels, the system ones are used
  rm -rf kokkos kokkos-kernels
  # Remove the bundled nanoflann, the system one is used
  rm src/tpl/nanoflann.hpp
  # Use nanoflann::SearchParameters, which replaced nanoflann::SearchParams in nanoflann 1.5
  sed -i 's/nanoflann::SearchParams sp;/nanoflann::SearchParameters sp;/' src/Compadre_PointCloudSearch.hpp
  # Keep size_t as the KD-tree index type, nanoflann 1.5 changed its default to uint32_t
  sed -i -e 's/L2_Simple_Adaptor<double, PointCloudSearch<view_type> >/L2_Simple_Adaptor<double, PointCloudSearch<view_type>, double, size_t>/' -e 's/PointCloudSearch<view_type>, \([123]\)> tree_type/PointCloudSearch<view_type>, \1, size_t> tree_type/' src/Compadre_PointCloudSearch.hpp
  # Use KokkosKernels::ArithTraits, which replaced Kokkos::ArithTraits in Kokkos Kernels 5 (upstream commit 8bf0240)
  sed -i -e 's|Kokkos::ArithTraits<|KokkosKernels::ArithTraits<|' -e 's|^#include <cstdlib>|#include "KokkosKernels_ArithTraits.hpp"\n&|' src/Compadre_LinearAlgebra.cpp
  # Build the unit tests with the system gtest instead of the copy bundled with Kokkos
  sed -i '/SET(GTEST_SOURCE_DIR/,/TARGET_COMPILE_FEATURES(compadre_gtest/c\    find_package(GTest REQUIRED)\n    add_library(compadre_gtest INTERFACE)\n    target_link_libraries(compadre_gtest INTERFACE GTest::gtest)' CMakeLists.txt
  # Install the example and test programs to /usr/lib/compadre/examples instead of /usr/bin, where generic names such as UnitTests would land
  sed -i 's|install(TARGETS ${tgt_name} DESTINATION bin)|install(TARGETS ${tgt_name} DESTINATION ${CMAKE_INSTALL_LIBDIR}/compadre/examples)|' cmake/bob.cmake
  # Install the pycompadre Python module, which upstream only builds in the build tree outside of its pip packaging
  sed -i '/target_link_libraries(_pycompadre PRIVATE compadre)/a\    install(TARGETS _pycompadre LIBRARY DESTINATION "${Python_SITEARCH}/pycompadre")\n    install(FILES pycompadre/__init__.py DESTINATION "${Python_SITEARCH}/pycompadre")' CMakeLists.txt
}

build() {
  cd "$pkgname-$pkgver"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DBUILD_SHARED_LIBS=ON -DCMAKE_SKIP_INSTALL_RPATH=ON -DKokkos_ROOT=/usr -DKokkosKernels_ROOT=/usr -DCompadre_USE_PYTHON=ON -DCompadre_USE_MPI=ON -DCompadre_TESTS=ON -DCompadre_EXAMPLES=ON -Wno-dev
  cmake --build build
}

check() {
  cd "$pkgname-$pkgver"
  ctest --test-dir build --output-on-failure
}

package() {
  cd "$pkgname-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE.md -t "$pkgdir"/usr/share/licenses/$pkgname/
  python -m compileall -d / "$pkgdir"/usr/lib
  python -O -m compileall -d / "$pkgdir"/usr/lib
}
