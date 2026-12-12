# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=compadre
_gfx=gfx942-apu
pkgname=$_name-rocm-$_gfx
pkgver=1.7.8
pkgrel=1
pkgdesc="Performance portable toolkit for Generalized Moving Least Squares (GMLS) particle discretization and remap, with Python interface (with ROCm for ${_gfx^^})"
arch=('x86_64')
url="https://github.com/sandialabs/$_name"
license=('BSD-2-Clause')
depends=('python'
         'python-numpy'
         'glibc'
         'libgcc'
         'libstdc++'
         "kokkos-rocm-$_gfx"
         "kokkos-kernels-rocm-$_gfx"
         'hip-runtime-amd'
         'rocm-openmp'
         'openmpi'
         'nanoflann')
makedepends=('cmake'
             'nanobind')
provides=("compadre=$pkgver"
          "compadre-rocm=$pkgver")
conflicts=('compadre'
           'compadre-rocm')
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('498b7655ef2c121ad8913d1e24c66fbe460abe41184fa4e7ac0dc3805fc3d7e0')

prepare() {
  cd "$_name-$pkgver"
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
  # Detect HIP from Kokkos_DEVICES, Kokkos 5 names its HIP target Kokkos::ROCM so the Kokkos::HIP target that compadre looks for never exists
  sed -i 's/TARGET Kokkos::HIP)/"HIP" IN_LIST Kokkos_DEVICES)/' CMakeLists.txt
  # Install the pycompadre Python module, which upstream only builds in the build tree outside of its pip packaging
  sed -i '/target_link_libraries(_pycompadre PRIVATE compadre)/a\    install(TARGETS _pycompadre LIBRARY DESTINATION "${Python_SITEARCH}/pycompadre")\n    install(FILES pycompadre/__init__.py DESTINATION "${Python_SITEARCH}/pycompadre")' CMakeLists.txt
}

build() {
  cd "$_name-$pkgver"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DCMAKE_CXX_COMPILER=/opt/rocm/bin/hipcc -DCMAKE_CXX_FLAGS="$CXXFLAGS -fcf-protection=none" -DCMAKE_PREFIX_PATH=/opt/rocm -DBUILD_SHARED_LIBS=ON -DCMAKE_SKIP_INSTALL_RPATH=ON -DKokkos_ROOT=/usr -DKokkosKernels_ROOT=/usr -DCompadre_USE_PYTHON=ON -DCompadre_USE_MPI=ON -DCompadre_USE_HIP=ON -DCompadre_TESTS=OFF -DCompadre_EXAMPLES=OFF -Wno-dev
  cmake --build build
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE.md -t "$pkgdir"/usr/share/licenses/$pkgname/
  python -m compileall -d / "$pkgdir"/usr/lib
  python -O -m compileall -d / "$pkgdir"/usr/lib
}
