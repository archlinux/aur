# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logos-blockchain-bin
pkgver=0.4.4
pkgrel=1
pkgdesc="Logos blockchain node"
arch=('x86_64' 'aarch64')
url="https://github.com/logos-blockchain/logos-blockchain"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/logos-blockchain/logos-blockchain/${pkgver}/LICENSE-APACHE2.0")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/logos-blockchain-node-linux-x86_64-${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/logos-blockchain-node-linux-aarch64-${pkgver}.tar.gz")
sha256sums=('8f3c95de851c0acc9d1cbaa95e500e4198408283b853ed3e355ce27112057b44')
sha256sums_x86_64=('470068520ec55a6d8b79298c578a552b25cdf51743eebe4ab4c89bd4ee479066')
sha256sums_aarch64=('d91e2ad200b2a55e7bae7b070706a2734a8a2726f9a42f6bef61404d3c7e36e4')

package() {
  install -Dm755 "logos-blockchain-node" "${pkgdir}/usr/bin/logos-blockchain-node"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
