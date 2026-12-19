# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=parcagpu
pkgdesc='CUDA CUPTI profiling library with USDT probes for Parca'
pkgver=0.4.2
pkgrel=1
url=https://github.com/parca-dev/parcagpu
arch=(x86_64)
license=(Apache-2.0)
makedepends=(cmake ninja systemtap)
depends=(cuda nvidia-utils glibc libgcc libstdc++)
# USDT semaphore references live in assembler notes; LTO incorrectly removes
# their definitions from the dtrace-generated object.
options=(!lto)
source=('parcagpu-0.4.2.tar.gz::https://github.com/parca-dev/parcagpu/archive/refs/tags/v0.4.2.tar.gz'
        'proton-bfc06a7e18f129da8832a433f993700036121daa.tar.gz::https://github.com/parca-dev/proton/archive/bfc06a7e18f129da8832a433f993700036121daa.tar.gz')
sha256sums=('3c952a3d2d8116e796073c6b838e1b07b03e66accf8a732d48270a8a58d32a02'
            '89f19144577b9c23a9c016895daca96718f2546eec32d85469ece9ab9cd21fb2')

prepare() {
  mv parcagpu-0.4.2 source
  cd source
  # Older CUPTI headers expose only cuMemHostAlloc. Keep the v2 probe where available.
  if ! grep -qw CUPTI_DRIVER_TRACE_CBID_cuMemHostAlloc_v2 /opt/cuda/extras/CUPTI/include/cupti_driver_cbid.h /opt/cuda/include/cupti_driver_cbid.h 2>/dev/null; then
    sed -i "/X(cuMemHostAlloc_v2)/d" src/cupti.cpp
  fi
  rmdir proton
  mv "$srcdir/proton-bfc06a7e18f129da8832a433f993700036121daa" proton
  # Unused upstream test cubin is not a build input or package payload.
  rm -f test/pc_sample_toy.cubin
}

build() {
  cmake -S source -B build -G Ninja -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr \
     -DPARCAGPU_VERSION=v$pkgver -DCUDAToolkit_ROOT=/opt/cuda \
    '-DCUDA_INCLUDE_DIR=/opt/cuda/include;/opt/cuda/extras/CUPTI/include'
  cmake --build build
}

check() {
  # Upstream CPU harness drives the actual profiling library with mock APIs.
  LD_LIBRARY_PATH="$srcdir/build/lib" PARCAGPU_DEBUG=1 \
    build/bin/test_cupti_prof "$srcdir/build/lib/libparcagpucupti.so" \
    --threads=2 --launch-rate=1000 --graph-rate=100 --duration=2
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -d "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/parcagpu-run" <<'SH'
#!/bin/sh
export CUDA_INJECTION64_PATH=/usr/lib/parcagpu/libparcagpucupti.so
export LD_LIBRARY_PATH=/opt/cuda/extras/CUPTI/lib64${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
exec "$@"
SH
  chmod 755 "$pkgdir/usr/bin/parcagpu-run"
  install -Dm644 source/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 source/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
