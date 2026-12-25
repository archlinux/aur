pkgname=tide-island-new
pkgver=0.2.1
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

build() {
  cmake -S "Tide-Island-New-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
sha256sums=('46597085bfa3f976fc3abc2198216f6224a4039ecb995e8060d8ec2b739e4f2e')
