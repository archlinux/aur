# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=muxy-bin
pkgver=2.6.0
pkgrel=1
pkgdesc="Lightweight and Memory efficient terminal multiplexer"
arch=('x86_64' 'aarch64')
url="https://github.com/muxy-app/muxy"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/muxy-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/muxy-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('6281cc80b04622c2291f77402f6ffe19e13a1f0f40dbbc04f58683a8e17e9296')
sha256sums_aarch64=('23e9090148ed75cf07a9059bed9c408611cf09920ca84d7bae9a79040a7e8c9d')

package() {
  install -Dm755 "muxy" "${pkgdir}/usr/bin/muxy"
  install -Dm755 "muxy-server" "${pkgdir}/usr/bin/muxy-server"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
