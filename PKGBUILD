# Maintainer: Marco Scardovi <scardracs at disroot dot org>

pkgname=orbis-reframe
pkgver=0.12.0
pkgrel=2
pkgdesc='Native Linux editor for 360° footage'
arch=('x86_64')
url='https://github.com/Schabo/orbis-reframe'
license=('GPL-3.0-or-later')
depends=(
  'ffmpeg'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'ncnn'
  'onnxruntime'
  'opencv'
  'qt6-base'
  'qt6-svg'
  'qt6-wayland'
  'vulkan-icd-loader'
  'zlib'
)
makedepends=(
  'cmake'
  'glslang'
  'ninja'
  'nlohmann-json'
  'vulkan-headers'
)
optdepends=(
  'libpulse: audio playback (PipeWire Pulse is compatible)'
  'nvidia-utils: NVIDIA Vulkan decode and NVENC export'
  'vulkan-radeon: AMD Vulkan'
  'vulkan-intel: Intel Vulkan'
  'libva-mesa-driver: AMD/Mesa VA-API export'
  'intel-media-driver: Intel VA-API export'
)
source=(
  "$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.xz"
  'opencv5-features-include.patch'
)
sha256sums=(
  'a496109e9f7cf9dd189e0b2e4a2f47af381cf816a5c4b3331c577e5eacb1dec6'
  '476834c4dccc086e70e462ea0e7d86ceb5509a3841f67718e7f55d6c296d5eb1'
)
# Wayland + Vulkan GPU required at runtime (NVIDIA tested upstream; AMD/Intel best-effort).

prepare() {
  cd "$pkgname-$pkgver"
  # OpenCV 5: goodFeaturesToTrack moved from <opencv2/imgproc.hpp> to
  # <opencv2/features.hpp>; fixed upstream in PlateTracking.cpp already.
  patch -Np1 -i "$srcdir/opencv5-features-include.patch"
}

build() {
  local cmake_options=(
    -B build
    -S "$pkgname-$pkgver"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX=/usr
    -DORBIS_SOURCE_TREE_FALLBACK=OFF
    -DORBIS_ORT_BUILD_PATH=OFF
    -DORBIS_REQUIRE_ALL_FEATURES=ON
    -Wno-dev
  )

  cmake "${cmake_options[@]}"
  cmake --build build --target orbis-reframe
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  install -Dm644 "$pkgname-$pkgver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
