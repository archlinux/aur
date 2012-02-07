# Maintainer: Jan Alexander Steffens (heftig) <jan.steffens@gmail.com>

pkgname=gnome-video-effects
pkgver=0.3.0
pkgrel=2
pkgdesc="A collection of GStreamer effects"
arch=('any')
url="http://www.gtk.org/"
license=('GPL2')
depends=('gstreamer0.10')
makedepends=('intltool')
source=(http://download.gnome.org/sources/$pkgname/${pkgver%.*}/$pkgname-$pkgver.tar.bz2)
sha256sums=('c637f81f5da65846247c6f28d139a7ac0ef294c737cd0da5288b4d2e36b08e7d')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  ./configure \
    --prefix=/usr \
    --sysconfdir=/etc
  make
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}

# vim:set ts=2 sw=2 et:
