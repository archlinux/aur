# Maintainer: Thomas Ludwig <business at tludwig dot dev>

_pkgname="hyprscreenshot"
pkgname="$_pkgname"
pkgver=0.1.1
pkgrel=1
pkgdesc="A hyprtoolkit-based screenshot utility"
arch=('x86_64' 'aarch64')
url="https://github.com/hyprwm/hyprscreenshot"
license=('BSD-3-Clause')
provides=('hyprscreenshot-bin')
conflicts=('hyprscreenshot' 'hyprscreenshot-bin' 'hyprscreenshot-git')

depends=(
  cairo
  'hyprtoolkit>=0.9.0'
  'hyprutils>=0.14.3'
  libdrm
  libpng
  libxkbcommon
  pixman
)
makedepends=(
  cmake
  ninja
)

_pkgsrc="$_pkgname-$pkgver"
source=("$_pkgsrc.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c59f3da203bab9666d83baf9fbc433d918a65bd25481dddc9e5a2277381a21db')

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

