# Maintainer: Antônio Breno <coisasaletaorias@gmail.com>
pkgname=parolu
pkgver=0.1.2
pkgrel=1
pkgdesc="Simple offline text-to-speech application built on Piper"
arch=('any')
url="https://github.com/wbernard/Parolu"
license=('GPL-3.0-or-later')
depends=(
  'gst-plugins-base'
  'gst-plugins-good'
  'gstreamer'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'piper-tts'
  'python'
  'python-gobject'
  'python-numpy'
  'python-requests'
)
makedepends=('meson')
checkdepends=('appstream' 'desktop-file-utils')
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
  "fix-system-paths.patch"
)
sha256sums=('add94e16eee3daf49389e61171eef363a4e92fa0d061007204cbe365a6d9d3c1'
            '117351a3b10139b68ebc3e87d5d3ae63415719feb6003fcfd7e50bd62198281d')

prepare() {
  cd "Parolu-$pkgver"
  patch -Np1 -i "$srcdir/fix-system-paths.patch"
}

build() {
  arch-meson "Parolu-$pkgver" build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
