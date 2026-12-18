# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Maintainer: Michał Wojdyła < micwoj9292 at gmail dot com >
# Contributor: wolftankk <wolftankk@gmail.com>
pkgname=php-protobuf
pkgver=5.37.0
pkgrel=1
pkgdesc="Google's language-neutral, platform-neutral, extensible mechanism for serializing structured data."
url="https://pecl.php.net/package/protobuf"
arch=('x86_64' 'i686')
license=('BSD-3-Clause')
depends=(
    'glibc'
    'php'
)
backup=('etc/php/conf.d/protobuf.ini')

source=(
	"https://pecl.php.net/get/protobuf-${pkgver}.tgz"
)

sha256sums=('e22f2710dd60bbdf0083d19ce7e377e22ed0bb6f720a2f688e4e94ab2cfed032')

build() {
  cd "$srcdir/protobuf-$pkgver/"

  phpize
  ./configure --prefix=/usr
  make
}

check() {
  cd "$srcdir/protobuf-$pkgver/"

  make test
}
package() {
  cd "$srcdir/protobuf-$pkgver/"

  make INSTALL_ROOT="$pkgdir" install
  echo 'extension=protobuf.so' > protobuf.ini 
  install -Dm644 protobuf.ini "$pkgdir/etc/php/conf.d/protobuf.ini"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
