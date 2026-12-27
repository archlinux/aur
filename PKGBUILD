# Maintainer: Reynaldo Gil <gilcu3@gmail.com>

pkgname=desproxy
pkgver=0.1.2
pkgrel=1
pkgdesc="TCP tunnel for HTTP proxies"
arch=('i686' 'x86_64')
url="https://github.com/gilcu3/desproxy"
license=('GPL-2.0-only')
depends=('glibc' 'libevent')
makedepends=('git')
checkdepends=('python')
options=('!emptydirs')
source=("git+$url.git#tag=v$pkgver")
sha256sums=('41b37cff18451dd3b0b6175feb9c6faad14f73f1f178edce6f93320356f25c6a')

build() {
  cd "$pkgname"
  ./configure --prefix=/usr
  make
}

check() {
  cd "$pkgname"
  make check
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" install
  install -Dm644 COPYING "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 doc/manual-en.html "$pkgdir/usr/share/doc/$pkgname/manual.html"
  install -Dm644 doc/config-en.html "$pkgdir/usr/share/doc/$pkgname/config.html"
}
