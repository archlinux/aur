pkgname=tide-island-new
pkgver=0.2.0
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
  'python: tide-island-new-spotify-setup'
  'spicetify-cli: like Spotify songs from the island'
)

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c9b86fff9d289b22c4fb9b248280d89ba6c4bbc9bb1668145fd0774f7c072055')

build() {
  cmake -S "Tide-Island-New-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
