# Maintainer: mFat (https://github.com/mfat)
pkgname=gtkghostty
pkgver=0.13.0
pkgrel=1
pkgdesc='GTK 4 terminal widget on libghostty-vt'
arch=(x86_64 aarch64)
url='https://github.com/mfat/gtkghostty'
license=(LGPL-2.1-or-later)
depends=(glib2 glibc graphene gtk4 libghostty-vt pango)
makedepends=(gobject-introspection meson vala)
checkdepends=(python-gobject python-pytest xdotool xorg-server-xvfb xorg-xauth xorg-xmodmap)
optdepends=('python-gobject: use from Python')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3c3e6c5c8a98468fa964b50ab1a6c1f210238c7d2c2edbd52169759b5b8a6d08')

build() {
  arch-meson "$pkgname-$pkgver" build -Dvapi=true
  meson compile -C build
}

check() {
  GDK_BACKEND=x11 xvfb-run -a meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
