# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=kokkos
pkgbase=kokkos-rocm
_gfx=('gfx906'
      'gfx908'
      'gfx90a'
      'gfx942'
      'gfx942-apu'
      'gfx950'
      'gfx1030'
      'gfx1100'
      'gfx1101'
      'gfx1103'
      'gfx1151'
      'gfx1152'
      'gfx1201')
pkgname=("${_gfx[@]/#/$pkgbase-}")
pkgver=5.3.1
pkgrel=1
pkgdesc="C++ performance portability programming ecosystem (with ROCm)"
arch=('x86_64')
url="https://github.com/$_name/$_name"
license=('Apache-2.0 WITH LLVM-exception')
depends=('bash'
         'glibc'
         'libgcc'
         'libstdc++'
         'hwloc'
         'libquadmath'
         'hip-runtime-amd'
         'rocm-openmp'
         'rocthrust')
makedepends=('cmake')
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('65eee92984a3ea04358a5f3ee8d6c9bde2218319573ce162fc4cf34164d97374')

prepare() {
  cd "$_name-$pkgver"
  # Let hipcc find quadmath.h, which only gcc's versioned include directory has: Kokkos::LIBQUADMATH gets it as -idirafter, looked up from gcc when a project loads Kokkos so it survives gcc updates
  sed -i 's|^include("${Kokkos_CMAKE_DIR}/KokkosTargets.cmake")$|&\nexecute_process(COMMAND gcc -print-file-name=include OUTPUT_VARIABLE _kokkos_gcc_include OUTPUT_STRIP_TRAILING_WHITESPACE)\nif(TARGET Kokkos::LIBQUADMATH AND EXISTS "${_kokkos_gcc_include}/quadmath.h")\n  set_property(TARGET Kokkos::LIBQUADMATH APPEND PROPERTY INTERFACE_COMPILE_OPTIONS "-idirafter${_kokkos_gcc_include}")\nendif()\nunset(_kokkos_gcc_include)|' cmake/KokkosConfig.cmake.in
}

build() {
  cd "$_name-$pkgver"
  for _arch in "${_gfx[@]}"; do
    _option=${_arch^^}
    cmake -S . -B build-$_arch -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DCMAKE_CXX_COMPILER=/opt/rocm/bin/hipcc -DCMAKE_CXX_FLAGS="$CXXFLAGS -fcf-protection=none" -DCMAKE_PREFIX_PATH=/opt/rocm -DBUILD_SHARED_LIBS=ON -DKokkos_ENABLE_SERIAL=ON -DKokkos_ENABLE_OPENMP=ON -DKokkos_ENABLE_HIP=ON -DKokkos_ARCH_AMD_${_option//-/_}=ON -DKokkos_ENABLE_ROCTHRUST=ON -DKokkos_ENABLE_HWLOC=ON -DKokkos_ENABLE_LIBDL=ON -DKokkos_ENABLE_LIBQUADMATH=ON -DCMAKE_REQUIRED_INCLUDES="$(gcc -print-file-name=include)" -DKokkos_ENABLE_TUNING=ON -Wno-dev
    cmake --build build-$_arch
  done
}

_package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" cmake --install build-$1
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}

for _arch in "${_gfx[@]}"; do
  eval "package_$pkgbase-$_arch() {
    pkgdesc=\"C++ performance portability programming ecosystem (with ROCm for ${_arch^^})\"
    provides=(\"kokkos=\$pkgver\"
              \"kokkos-rocm=\$pkgver\")
    conflicts=('kokkos'
               'kokkos-rocm')
    _package $_arch
  }"
done
