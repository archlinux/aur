# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=xnnpack
pkgver=0.0.20261219.g8bb8901
pkgrel=1
pkgdesc='Optimized neural network inference operators for CPUs'
arch=(x86_64)
url=https://github.com/google/XNNPACK
license=(BSD-3-Clause BSD-2-Clause MIT)
depends=(glibc libstdc++ libgcc)
makedepends=(cmake ninja)
options=(!lto)
source=('xnnpack-8bb89014d70845be6aa88bc7f18d2cbb166ced70.tar.gz::https://github.com/google/XNNPACK/archive/8bb89014d70845be6aa88bc7f18d2cbb166ced70.tar.gz'
        'pthreadpool-29d52fac2d329118e0223a9348c5ca761bceda5e.tar.gz::https://github.com/google/pthreadpool/archive/29d52fac2d329118e0223a9348c5ca761bceda5e.tar.gz'
        'cpuinfo-783a616b2197d7e48d6507210d1d0009fbf1f590.tar.gz::https://github.com/pytorch/cpuinfo/archive/783a616b2197d7e48d6507210d1d0009fbf1f590.tar.gz'
        'googletest-845e54d32d86ee1bb872ebb5b1c755e6e3a94c34.tar.gz::https://github.com/google/googletest/archive/845e54d32d86ee1bb872ebb5b1c755e6e3a94c34.tar.gz'
        'fxdiv-63058eff77e11aa15bf531df5dd34395ec3017c8.tar.gz::https://github.com/Maratyszcza/FXdiv/archive/63058eff77e11aa15bf531df5dd34395ec3017c8.tar.gz')
sha256sums=('8f0843bed7a215c27b035819180e24b4e9262eb1f7b87bd3d91b74d7c51565e1'
            'c17dedfd3cf35fdf6d4671ce6e089b2339c19775f1b06d62a75b7030e523a417'
            '4bc79238a99a4131eb7865c5917b712ece65e893be91d45d219623538ed93e92'
            'd1e401e5b0de8b7482c0baeef5ed3c0e8cb3f1ca88699a8b2563aee0b5a128b2'
            'ec74d882a0a47cfd9c0f95bc4fae9901a4ade802a96a3b76e02671bb7340a4c5')

prepare() {
  mv XNNPACK-8bb89014d70845be6aa88bc7f18d2cbb166ced70 xnnpack
  mv pthreadpool-29d52fac2d329118e0223a9348c5ca761bceda5e pthreadpool
  mv cpuinfo-783a616b2197d7e48d6507210d1d0009fbf1f590 cpuinfo
  mv googletest-845e54d32d86ee1bb872ebb5b1c755e6e3a94c34 googletest
  mv FXdiv-63058eff77e11aa15bf531df5dd34395ec3017c8 fxdiv
}

build() {
  cmake -S xnnpack -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON -DXNNPACK_LIBRARY_TYPE=shared \
    -DXNNPACK_ENABLE_KLEIDIAI=OFF -DXNNPACK_BUILD_TESTS=ON \
    -DXNNPACK_BUILD_BENCHMARKS=OFF -DCPUINFO_SOURCE_DIR="$srcdir/cpuinfo" \
    -DPTHREADPOOL_SOURCE_DIR="$srcdir/pthreadpool" -DFXDIV_SOURCE_DIR="$srcdir/fxdiv" \
    -DGOOGLETEST_SOURCE_DIR="$srcdir/googletest"
  cmake --build build --target XNNPACK
}

check() {
  cmake --build build --target softmax-nc-test
  local test_bin
  test_bin=$(find build -type f -name softmax-nc-test -print -quit)
  "$test_bin"
}

package() {
  install -Dm755 build/libXNNPACK.so "$pkgdir/usr/lib/libXNNPACK.so"
  install -Dm644 xnnpack/include/xnnpack.h pthreadpool/include/pthreadpool.h -t "$pkgdir/usr/include"
  local dep
  for dep in xnnpack cpuinfo pthreadpool fxdiv; do
    install -Dm644 "$dep/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/$dep"
  done
}
