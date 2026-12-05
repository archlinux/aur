# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=kblas-gpu
pkgname=kblas-gpu
pkgver=2026.11.11
pkgrel=1
pkgdesc="High performance CUDA library for a subset of BLAS and LAPACK routines, with batched and tile low-rank operations"
arch=('x86_64')
url="https://github.com/ecrc/$_name"
license=('BSD-3-Clause')
depends=('glibc'
         'libgcc'
         'libgomp'
         'libstdc++'
         'blas'
         'cuda'
         'magma-cuda')
makedepends=('cmake')
_tag="sync-${pkgver//./-}"
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz"
        'magma-config-paths.patch'
        'target-sm-architectures.patch'
        'shared-library-duplicate-symbols.patch')
sha256sums=('bf469773e0c5c9343267f40095904098d079116b9cfadacc6e8feb3d0a6321ca'
            'b7b8cccc17ff2d0b6c75bc4f61b6b27c5ded8ecb0faf4363cd3daa0b399774b4'
            'b526163b607c7d8f13d4683a8f95cdbd6341f7ee03f92dc479dd0281c1b2469a'
            '1284d4e9a1f46b1b1770372af10ac04c576dde1b37c923dd7e23312bc72c6d5e')

prepare() {
  cd "$_name-$_tag"
  # Look for MAGMA where the build found it in the installed CMake config, since FindMAGMA.cmake doesn't search /opt/cuda/targets/x86_64-linux and find_package(kblasgpu) fails without magma_PREFIX
  patch -Np1 -i ../magma-config-paths.patch
  # Set TARGET_SM to the lowest architecture built instead of CMAKE_CUDA_ARCHITECTURES, since with "all" the sources' #if (TARGET_SM >= 30) takes it as 0 and stops on "CUDA shuffle is not supported for pre-KEPLER architectures"
  patch -Np1 -i ../target-sm-architectures.patch
  # Build Xtrmm.cu and Xtrsm.cu once, make the gemm_mgpu helpers in gemm_aux.cuh static and give the extern "C" ACA functions per-precision names, since all of these were defined in several objects and linking libkblasgpu.so failed with "multiple definition"
  patch -Np1 -i ../shared-library-duplicate-symbols.patch
}

build() {
  cd "$_name-$_tag"
  cmake -S . -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None -DBUILD_SHARED_LIBS=ON -DCMAKE_POSITION_INDEPENDENT_CODE=ON -DCMAKE_CUDA_COMPILER=/opt/cuda/bin/nvcc -DCMAKE_CUDA_ARCHITECTURES=all -D_SUPPORT_BLAS2_=ON -D_SUPPORT_BLAS3_=ON -D_SUPPORT_BATCH_TR_=ON -D_SUPPORT_TLR_=ON -D_SUPPORT_SVD_=ON -D_SUPPORT_LAPACK_=ON -D_USE_MAGMA_=ON -Dmagma_PREFIX=/opt/cuda/targets/x86_64-linux -Wno-dev
  cmake --build build
}

package() {
  cd "$_name-$_tag"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
