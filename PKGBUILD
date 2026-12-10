# Maintainer: Thomas Ludwig <business at tludwig dot dev>

_pkgname="hyprscreenshot"
pkgname="$_pkgname"
pkgver=0.1.0
pkgrel=1
pkgdesc="A hyprtoolkit-based screenshot utility"
arch=('x86_64' 'aarch64')
url="https://github.com/hyprwm/hyprscreenshot"
license=('BSD-3-Clause')
provides=('hyprscreenshot-bin')
conflicts=('hyprscreenshot' 'hyprscreenshot-bin' 'hyprscreenshot-git')

depends=(
  cairo
  hyprtoolkit
  hyprutils
  libdrm
  libpng
  libxkbcommon
  pixman
)
makedepends=(
  cmake
  ninja
)

_commit=eb9d03e997cdec3547cd3c44841855a2322c6ac2
_pkgsrc="$_pkgname-$_commit"
source=("$_pkgsrc.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('SKIP')

build() {
  local cmake_options=(
    -B build
    -S "$_pkgsrc"
    -G Ninja
    -W no-dev
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_pkgsrc/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}

