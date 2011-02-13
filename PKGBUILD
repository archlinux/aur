# Maintainer: Jan "heftig" Steffens <jan.steffens@gmail.com>
pkgname=gnome-video-effects
pkgver=0.2.0
pkgrel=1
pkgdesc="A collection of GStreamer effects"
arch=('any')
url="http://www.gtk.org/"
license=('GPL2')
depends=('gstreamer0.10')
makedepends=('intltool')
source=(http://download.gnome.org/sources/$pkgname/${pkgver%.*}/$pkgname-$pkgver.tar.bz2)
sha256sums=('1247e8dbaf5c062ad19d84a40dba285d7ad9d4142cee00a4c13bccde0093bc16')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  ./configure \
    --prefix=/usr \
    --sysconfdir=/etc
  make
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
