# Maintainer: Jan Alexander Steffens (heftig) <jan.steffens@gmail.com>

pkgname=gnome-video-effects
pkgver=0.4.1
pkgrel=1
pkgdesc="A collection of GStreamer effects"
arch=('any')
url="http://www.gtk.org/"
license=('GPL2')
makedepends=('intltool')
source=(http://download.gnome.org/sources/$pkgname/${pkgver:0:3}/$pkgname-$pkgver.tar.xz)
sha256sums=('34be42713a97caf698b84ce7e1158aa21cc0977df7f7a7477cece226bc8d844a')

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
