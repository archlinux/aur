# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logos-blockchain-bin
pkgver=0.4.0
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
sha256sums_x86_64=('b2fdc038efe9ddab1cc5528db713fd39e5735552215ddee1387b6ca95693fff0')
sha256sums_aarch64=('66ed553a2b8b849e9411e66dfec8de4a042a5ce4d5b1dff8d1f1388529211b4c')

package() {
  install -Dm755 "logos-blockchain-node" "${pkgdir}/usr/bin/logos-blockchain-node"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
