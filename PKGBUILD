# Maintainer: Jan Alexander Steffens (heftig) <jan.steffens@gmail.com>

pkgname=gnome-video-effects
pkgver=0.4.0
pkgrel=1
pkgdesc="A collection of GStreamer effects"
arch=('any')
url="http://www.gtk.org/"
license=('GPL2')
depends=('gstreamer0.10')
makedepends=('intltool')
source=(http://download.gnome.org/sources/$pkgname/${pkgver%.*}/$pkgname-$pkgver.tar.xz)
sha256sums=('8f7f674b23abab88fac1c10db8eda0cfc7bff1c39413f2959203b9755575bde7')

build() {
  cd $pkgname-$pkgver
  ./configure \
    --prefix=/usr \
    --sysconfdir=/etc
  make
}

package() {
  cd $pkgname-$pkgver
  make DESTDIR="$pkgdir" install
}

# vim:set ts=2 sw=2 et:
