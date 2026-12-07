# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=magistrate
pkgver=1.7.0
pkgrel=2
pkgdesc="Serialization and checkpointing library for C++, with Kokkos support"
arch=('x86_64')
url="https://github.com/DARMA-tasking/$pkgname"
license=('BSD-3-Clause')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'kokkos'
         'kokkos-kernels')
makedepends=('cmake')
checkdepends=('gtest'
              'openmpi')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('0a0f9af4b34c5f92f4594aaa23f475ed8d5fe22171c7ff2e268f7ae648e605e2')

prepare() {
  cd "$pkgname-$pkgver"
  # Install the CMake package files to lib/cmake instead of /usr/cmake, which find_package does not search on Linux
  sed -i 's|\(DESTINATION *\)cmake$|\1lib/cmake/magistrate|' CMakeLists.txt src/CMakeLists.txt
  # Keep the old checkpoint name usable with find_package(checkpoint): give checkpointConfig.cmake its own lib/cmake/checkpoint folder, loading magistrateConfig.cmake so the targets and their Kokkos and Kokkos Kernels dependencies are found
  sed -i '/checkpointConfig.cmake"$/,/COMPONENT/s|lib/cmake/magistrate|lib/cmake/checkpoint|' CMakeLists.txt
  sed -i 's|${SELF_DIR}/magistrateTargets.cmake|${SELF_DIR}/../magistrate/magistrateConfig.cmake|' cmake/checkpointConfig.cmake.in
  # Define magistrate::all_libs, the target Trilinos packages (TeuchosComm) link when they use an installed magistrate, as Trilinos does for its bundled copy
  printf '%s\n' 'if(NOT TARGET magistrate::all_libs)' '  add_library(magistrate::all_libs INTERFACE IMPORTED)' '  target_link_libraries(magistrate::all_libs INTERFACE vt::lib::checkpoint)' 'endif()' >> cmake/magistrateConfig.cmake.in
}

build() {
  cd "$pkgname-$pkgver"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DBUILD_SHARED_LIBS=ON -DKokkos_DIR=/usr/lib/cmake/Kokkos -DKokkosKernels_DIR=/usr/lib/cmake/KokkosKernels -Dmagistrate_tests_enabled=ON -Dmagistrate_mpi_enabled=ON -Wno-dev
  cmake --build build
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
