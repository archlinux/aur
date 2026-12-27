# Maintainer: Lex Black <autumn-wind at web dot de>
# Contributor: Giedrius Slavinskas <giedrius25@gmail.com>

pkgname=opendict
pkgver=0.9.0
pkgrel=1
pkgdesc="Multiplatform computer dictionary software"
arch=('any')
url="http://opendict.sourceforge.net/"
license=('GPL-2.0-only')
depends=('python-wxpython' 'xdg-utils' 'desktop-file-utils' 'gtk-update-icon-cache')
source=(${pkgname}-${pkgver}.tar.gz::https://github.com/nerijus/${pkgname}/archive/${pkgver}.tar.gz)
md5sums=('f6ae2062fb013d2408853691d204fcae')


package() {
  cd $pkgname-$pkgver

  make DESTDIR="$pkgdir"/usr install

  # Fix makefile symlink
  cd "$pkgdir"/usr/bin
  ln -sf ../share/opendict/opendict.py opendict
}
