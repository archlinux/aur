# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=php-inotify
pkgver=3.0.1
pkgrel=1
pkgdesc="Inotify bindings for PHP 7+."
arch=('x86_64')
url="https://github.com/arnaud-lb/php-inotify "
license=('PHP')
depends=('php')
backup=('etc/php/conf.d/inotify.ini')
source=("${pkgname}-${pkgver}-${pkgrel}.tar.gz::https://github.com/arnaud-lb/php-inotify/archive/$pkgver.tar.gz")
sha256sums=('4f3fccd9d793f4f84dd489b719b1a04dc4526c51035336cc6d23c5b04343dce4')

build() {
  cd "$srcdir/php-inotify-$pkgver"

  phpize
  ./configure --prefix=/usr
  make
}

package() {
  cd "$srcdir/php-inotify-$pkgver"

  make INSTALL_ROOT="$pkgdir" install
  echo ';extension=inotify.so' > inotify.ini
  install -Dm644 inotify.ini "$pkgdir/etc/php/conf.d/inotify.ini"
}

# vim:set ts=2 sw=2 et:
