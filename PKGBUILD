pkgname=xmltooling
pkgver=3.3.1
pkgrel=1
pkgdesc="Shibboleth Project's XML processing library"
url="https://shibboleth.atlassian.net/wiki/spaces/SP3/pages/2067398797/XMLTooling-C"
license=(Apache)
arch=(x86_64)
depends=(
  curl
  gcc-libs
  log4shib
  openssl-3
  xerces-c
  xml-security-c
  zlib
)
makedepends=(
  boost
  doxygen
  git
)
#source=("https://shibboleth.net/downloads/c++-opensaml/$pkgver/$pkgname-$pkgver.tar.gz"
#        "https://shibboleth.net/downloads/c++-opensaml/$pkgver/$pkgname-$pkgver.tar.gz.asc")
source=("git+https://codeberg.org/Shibboleth/cpp-xmltooling#tag=$pkgver?signed")
sha256sums=('ea50d493a00f825a1f19fe53428d70fa313c8ed9bce4e96045055f4beac3b6bc')
validpgpkeys=('DCAA15007BED9DE690CD9523378B845402277962')

prepare() {
  cd cpp-xmltooling
  autoreconf -fi
}

build() {
  cd cpp-xmltooling
  export PKG_CONFIG_PATH="/usr/lib/openssl-3/pkgconfig"
  export CXXFLAGS+=" -std=gnu++14"
  export LDFLAGS+=" -L/usr/lib/openssl-3"
  ./configure --prefix=/usr --sysconfdir=/etc
  make
}

package() {
  cd cpp-xmltooling
  make DESTDIR="$pkgdir" install
}

# vim: ts=2:sw=2:et:
