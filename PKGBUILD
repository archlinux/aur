pkgname=librelp
pkgver=1.15.0
pkgrel=1
pkgdesc="The Reliable Event Logging Protocol"
url="https://www.rsyslog.com/librelp/"
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
license=('GPL-3.0-only')
depends=('gnutls')
makedepends=('autoconf')
source=("librelp-$pkgver.tar.gz::https://github.com/rsyslog/librelp/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4d3cdb5a6c72c6b31dd94b5b1f72e1fd1d62f4c3aaa04828cb64784425f7b1d2')

build() {
  cd "${pkgname}-${pkgver}"
  autoreconf -fi
  ./configure --prefix=/usr
  make
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
