# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zentinel-bin
pkgver=26.12_15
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
sha256sums_x86_64=('a0937389233c2e443dc85c5eda113a3925527067ca15ff53a7a77c82577d04df')
sha256sums_aarch64=('d94a1315c4f9fb69315584aaeb86d9acff43632737f0d033d1f5e1df5e9bf4ba')

package() {
  install -Dm755 "./zentinel" "${pkgdir}/usr/bin/zentinel"
  install -Dm755 "./zentinel-echo-agent" "${pkgdir}/usr/bin/zentinel-echo-agent"
  install -Dm755 "./zentinel-gateway" "${pkgdir}/usr/bin/zentinel-gateway"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
