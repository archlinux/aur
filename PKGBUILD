# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=kokkos
pkgname=kokkos-sycl
pkgver=5.3.1
pkgrel=4
pkgdesc="C++ performance portability programming ecosystem (with SYCL)"
arch=('x86_64')
url="https://github.com/$_name/$_name"
license=('Apache-2.0 WITH LLVM-exception')
depends=('bash'
         'glibc'
         'libgcc'
         'libstdc++'
         'hwloc'
         'libquadmath'
         'intel-oneapi-compiler-shared-runtime-libs'
         'intel-oneapi-compiler-dpcpp-cpp-runtime-libs'
         'intel-oneapi-openmp'
         'onedpl')
makedepends=('cmake'
             'intel-oneapi-dpcpp-cpp'
             'procps-ng')
provides=("kokkos=$pkgver")
conflicts=('kokkos')
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('65eee92984a3ea04358a5f3ee8d6c9bde2218319573ce162fc4cf34164d97374')

prepare() {
  cd "$_name-$pkgver"
  # Link SVML by name instead of the versioned oneAPI path find_library returns, which Kokkos::kokkossimd would export into KokkosTargets.cmake and break at the next oneAPI update
  sed -i 's/target_link_libraries(kokkossimd PUBLIC ${INTEL_SVML})/target_link_libraries(kokkossimd PUBLIC svml)/' simd/src/CMakeLists.txt
  # Let icpx find quadmath.h, which only gcc's versioned include directory has: Kokkos::LIBQUADMATH gets it as -idirafter, looked up from gcc when a project loads Kokkos so it survives gcc updates
  sed -i 's|^include("${Kokkos_CMAKE_DIR}/KokkosTargets.cmake")$|&\nexecute_process(COMMAND gcc -print-file-name=include OUTPUT_VARIABLE _kokkos_gcc_include OUTPUT_STRIP_TRAILING_WHITESPACE)\nif(TARGET Kokkos::LIBQUADMATH AND EXISTS "${_kokkos_gcc_include}/quadmath.h")\n  set_property(TARGET Kokkos::LIBQUADMATH APPEND PROPERTY INTERFACE_COMPILE_OPTIONS "-idirafter${_kokkos_gcc_include}")\nendif()\nunset(_kokkos_gcc_include)|' cmake/KokkosConfig.cmake.in
  # With Kokkos_ENABLE_TUNING, size SYCL teams of a parallel_reduce from the already wrapped reducer like CUDA and HIP do, or functors with their own join() fail the "Reducer must have a join member function" static_assert
  sed -i 's/^#ifdef KOKKOS_ENABLE_HIP$/#ifdef KOKKOS_ENABLE_SYCL\n                  ||\n                  std::is_same_v<typename Policy::execution_space, Kokkos::SYCL>\n#endif\n&/' core/src/impl/Kokkos_Tools_Generic.hpp
}

build() {
  cd "$_name-$pkgver"
  source /opt/intel/oneapi/setvars.sh
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DCMAKE_CXX_COMPILER=icpx -DBUILD_SHARED_LIBS=ON -DKokkos_ENABLE_SERIAL=ON -DKokkos_ENABLE_OPENMP=ON -DKokkos_ENABLE_SYCL=ON -DKokkos_ARCH_INTEL_GEN=ON -DKokkos_ENABLE_HWLOC=ON -DKokkos_ENABLE_LIBDL=ON -DKokkos_ENABLE_LIBQUADMATH=ON -DCMAKE_REQUIRED_INCLUDES="$(gcc -print-file-name=include)" -DKokkos_ENABLE_TUNING=ON -Wno-dev
  cmake --build build
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
