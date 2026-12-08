# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zentinel-bin
pkgver=26.12_8
pkgrel=1
pkgdesc="Security-first reverse proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/zentinelproxy/zentinel"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zentinelproxy/zentinel/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zentinel-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zentinel-${pkgver}-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('1592ff663dbc4fc5e762aa821dc276ef2b1d3fa692d775c417ef0ffc24c2b018')
sha256sums_aarch64=('123aca97f1d1bbc608bdf6a58fc75a4fea384f85a1c68cedd08d4653a4c55500')

package() {
  install -Dm755 "./zentinel" "${pkgdir}/usr/bin/zentinel"
  install -Dm755 "./zentinel-echo-agent" "${pkgdir}/usr/bin/zentinel-echo-agent"
  install -Dm755 "./zentinel-gateway" "${pkgdir}/usr/bin/zentinel-gateway"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
