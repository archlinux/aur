# Maintainer: Luna Jernberg <lunajernberg@gnome.org>


pkgname=gphoto
pkgver=3.0.1
pkgrel=1
pkgdesc="Photoviewer"
arch=('x86_64')
url="https://www.gnomemedia.org"
license=(GPL-3.0-only)
depends=('libchamplain' 'geoclue' 'gst-plugins-base' 'gst-plugins-bad' 'geocode-glib-2' 'goocanvas2')
makedepends=('intltool' 'itstool' 'python')
source=(http://www.gnomephoto.org/src/gphoto-3.0.1.tar.xz)
sha256sums=('f76d347cd013062ee1fdfcc86f9dee4890e89854d95e975ac92a883bba2ca449')

prepare() {
  cd $pkgname-$pkgver
  # https://gitlab.gnome.org/ole/gnome-radio/-/issues/4
  sed -i 's|geocode-glib-1.0|geocode-glib-2.0|' configure
}

build() {
  cd $pkgname-$pkgver
  ./configure --prefix=/usr --with-recording
  make
}

check(){
  cd $pkgname-$pkgver
  make check -k
}

package(){
  cd $pkgname-$pkgver
  make DESTDIR="$pkgdir" install
}

