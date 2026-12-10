# Maintainer: Thomas Ludwig <business at tludwig dot dev>

pkgname=hypriv
_pkgname=hypriv
pkgver=0.1.0
pkgrel=1
pkgdesc="An image viewer written in hyprtoolkit"
arch=('x86_64' 'aarch64')
url="https://github.com/hyprwm/hypriv"
license=('BSD-3-Clause')

depends=(
  exiv2
  'hyprtoolkit'
  'hyprutils'
  libdrm
  libxkbcommon
  pixman
)
makedepends=(
  cmake
  ninja
)
provides=("$_pkgname=$pkgver")
conflicts=(
  hypriv
  hypriv-bin
  hypriv-git
)

source=(
  "$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  'hyprutils-0.14.4.patch'
)
sha256sums=(
  'b5fd031653905a2bf67b0b8a5829cb2eef95cad68924fc502360bc3930a13977'
  '8e44d6bc2c01f20907b848a3cf6536a49304e13136849c955da2764c718ddd32'
)

prepare() {
  cd "$_pkgname-$pkgver"
  # Hyprutils 0.14.4 cannot parse positional arguments.
  patch -Np1 -i "$srcdir/hyprutils-0.14.4.patch"
}

build() {
  local cmake_options=(
    -B build
    -S "$_pkgname-$pkgver"
    -G Ninja
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}

