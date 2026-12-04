# Maintainer: Razvan Cojocaru <razvanc@mailbox.org>
pkgname=easy-dbuspp
pkgver=0.3.4
pkgrel=1
pkgdesc='Modern C++ D-Bus wrapper library that abstracts away the D-Bus machinery'
arch=('x86_64')
url='https://github.com/rzvncj/easy-dbuspp'
license=('AGPL-3.0-only')
depends=('glib2' 'gcc-libs')
makedepends=('meson' 'gcc')
checkdepends=('dbus')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/easy-dbuspp-$pkgver.tar.xz")
sha256sums=('e834a96cba5699a525b3438c9a7fd79cfc9279b24ce9e2faf8d5dceffc0ec777')
options=('!debug')

build() {
  arch-meson build "$pkgname-$pkgver"
  meson compile -C build
}

check() {
  dbus-run-session meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
