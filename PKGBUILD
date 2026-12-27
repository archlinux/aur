# Maintainer: Vladislav Minakov <v@minakov.pro>

pkgname=amneziawg-go
pkgdesc="AmneziaWG userspace implementation (Go) — AWG 3.1"
url="https://github.com/amnezia-vpn/amneziawg-go"
arch=("x86_64")
pkgver=3.1.20261221
pkgrel=1
license=('MIT')
makedepends=('go')
optdepends=('amneziawg-tools: tools for configuring AmneziaWG')
source=("$pkgname-$pkgver.tar.gz::https://github.com/amnezia-vpn/amneziawg-go/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('d742e657af45c4fa37836b10fd43dba832aa211a7f0cfd518b4d0145f3c88a2a6e10cf54fa911d1472f33283065989bfee2bf58c36ad56167ae38128f2d72105')

build() {
  cd "${pkgname}-${pkgver}"
  export GOFLAGS="-trimpath -mod=readonly -modcacherw"
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}/" install
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
