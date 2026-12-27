# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=webarchive
pkgver=1.2.4
pkgrel=1
pkgdesc="Browse offline ZIM archives"
arch=('any')
url="https://github.com/mhhemati0/WebArchive"
license=('GPL-3.0-or-later')
depends=(
  'gtk4'
  'libadwaita'
  'python-gobject'
  'python-libzim'
  'webkitgtk-6.0'
)
makedepends=('meson')
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
source=("WebArchive-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b5e23c661e403af212a899f82bda34f2d34222f257c13f64504705c58723423f')

build() {
  arch-meson "WebArchive-$pkgver" build
  meson compile -C build
}

check() {
  meson test -C build --no-rebuild --print-errorlogs
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
}
