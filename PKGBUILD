# Maintainer: Razvan Cojocaru <razvanc@mailbox.org>
pkgname=easy-dbuspp
pkgver=0.3.0
pkgrel=1
pkgdesc='Modern C++ D-Bus wrapper library that abstracts away the D-Bus machinery'
arch=('x86_64')
url='https://github.com/rzvncj/easy-dbuspp'
license=('AGPL-3.0-only')
depends=('glib2' 'gcc-libs')
makedepends=('meson' 'gcc')
checkdepends=('dbus')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/easy-dbuspp-$pkgver.tar.xz")
sha256sums=('5daa094d3c7b1da9099df325b11838ed60287f56b84b83a25ccadb4eb6d1d0a3')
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
