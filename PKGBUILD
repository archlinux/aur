# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logos-blockchain-bin
pkgver=0.4.2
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
sha256sums_x86_64=('1cb641889baecaad044320b81aac1e4e38a4388972284fa30e3d18fee15bbfb3')
sha256sums_aarch64=('d8c28c6c123aaf0fc725287dca3c719c33e7ad0e0879f65b61e0aadee068767f')

package() {
  install -Dm755 "logos-blockchain-node" "${pkgdir}/usr/bin/logos-blockchain-node"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
