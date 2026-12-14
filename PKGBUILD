# Maintainer: Marco Scardovi <scardracs at disroot dot org>
# Maintainer: Evert Vorster <evorster at gmail dot com>

pkgname=orbis-reframe
pkgver=0.14.0
pkgrel=1
pkgdesc='Native Linux editor for 360° footage'
arch=('x86_64')
url='https://github.com/Schabo/orbis-reframe'
license=('GPL-3.0-or-later')
depends=(
  'ffmpeg'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libva'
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
  'pkgconf'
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
)
sha256sums=(
  'ed615497f990febad051b6081e816a808a75125539ef3b184ac07580c54472e6'
)
# Wayland + Vulkan GPU required at runtime (NVIDIA tested upstream; AMD/Intel best-effort).

build() {
  local cmake_options=(
    -B build
    -S "$pkgname-$pkgver"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX=/usr
    -DORBIS_SOURCE_TREE_FALLBACK=OFF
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
