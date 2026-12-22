pkgname=tide-island-new
pkgver=0.1.1
pkgrel=1
pkgdesc="Dynamic island for Wayland"
arch=('x86_64')
url="https://github.com/enhaoswen/Tide-Island-New"
license=('GPL-3.0-only')
options=('!debug')

depends=(
  qt6-declarative
  wayland
  harfbuzz
  fontconfig
  freetype2
  libpipewire
  libxkbcommon
  systemd-libs
  libglvnd
  vulkan-icd-loader
  curl
  libutf8proc
)
makedepends=(
  cmake
  ninja
  vulkan-headers
)
optdepends=(
  'upower: battery state over D-Bus'
)

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2053525381e04de31e54869f56c239501a54fe8752f250afe03d853ad86a3cf2')

build() {
  cmake -S "Tide-Island-New-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
