pkgname=librelp
pkgver=2.0.2
pkgrel=1
pkgdesc="The Reliable Event Logging Protocol"
url="https://www.rsyslog.com/librelp/"
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
license=('GPL-3.0-only')
depends=('gnutls')
makedepends=('autoconf')
source=("librelp-$pkgver.tar.gz::https://github.com/rsyslog/librelp/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6e109f9272451b1acbe1eed498a452b85a5907caa88aa2e589a3b954f1b67e33')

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
