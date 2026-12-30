# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Rodrigo Sakaguchi <rodrigosaka@outlook.com>

_name=focustimer
pkgname="gnome-${_name}"
pkgver=1.1.8
pkgrel=1
pkgdesc='GNOME Shell extension that manages focus and break cycles with the Pomodoro technique'
arch=('i686' 'x86_64')
url='https://github.com/focustimerhq/FocusTimer'
license=('GPL-3.0-or-later')
depends=(
  'glib2'
  'gtk4'
  'libadwaita'
  'graphene'
  'pango'
  'gom'
  'libpeas-2'
  'wayland'
  'sqlite'
  'gstreamer'
  'json-glib'
  'cairo'
  'gobject-introspection'
  'dconf'
  'hicolor-icon-theme'
)
makedepends=('meson' 'vala')

source=("${_name}-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
sha256sums=('bb5f9650589bb23b0d9b651c15fab0e9d155bff6e81a108f9d3456e2d89bf88f')

build() {
  cd "$srcdir/FocusTimer-$pkgver"
  arch-meson build
  meson compile -C build
}

package() {
  cd "$srcdir/FocusTimer-$pkgver"
  meson install -C build --destdir "$pkgdir"
}

