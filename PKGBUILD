pkgname=librelp
pkgver=2.0.0
pkgrel=1
pkgdesc="The Reliable Event Logging Protocol"
url="https://www.rsyslog.com/librelp/"
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
license=('GPL-3.0-only')
depends=('gnutls')
makedepends=('autoconf')
source=("librelp-$pkgver.tar.gz::https://github.com/rsyslog/librelp/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('cc241eff4f104bd554d454c7152060859a975291cbed7eef57c30140d9f0c6d7')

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
