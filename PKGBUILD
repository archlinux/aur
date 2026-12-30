# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Auguste Pop <auguste [at] gmail [dot] com>
# Contributor: tee < teeaur at duck dot com >

pkgname=osdlyrics
pkgver=0.6.2
pkgrel=1
pkgdesc="A lyric show compatible with various media players"
arch=('x86_64')
url="https://github.com/osdlyrics/osdlyrics"
license=('GPL-3.0-or-later')
depends=('gtk3' 'dbus-glib' 'curl' 'libnotify' 'libmpd' 'xmms2'
         'glibc' 'hicolor-icon-theme' 'sqlite' 'pango' 'python'
         'python-pycurl' 'python-dbus' 'python-chardet'
         'python-gobject' 'python-mpd2' 'libayatana-appindicator')
makedepends=('intltool')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
b2sums=('816186ffca13baaf66339d59f096ddc3bfbdb42f52ceb414fc2a971c2d4695042ab18698ef7397afb3bc1cb817e27da1e8c3da13ef8490a7db4f2b7991413b9e')

prepare() {
  cd "$pkgname-$pkgver"

  # -Werror is really quite annoying
  ## automake: warning: possible forward-incompatibility.
  ## automake: At least a source file is in a subdirectory, but the 'subdir-objects'
  ## automake: automake option hasn't been enabled.
  sed -i 's/-Werror//g' configure.ac
  autoreconf -fi
}

build() {
  cd "$pkgname-$pkgver"
  ./configure --prefix=/usr
  make
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
