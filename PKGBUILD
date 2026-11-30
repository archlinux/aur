# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=screp-bin
pkgver=1.14.1
pkgrel=1
pkgdesc="StarCraft: Brood War replay parser"
arch=('x86_64')
url="https://github.com/icza/screp"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/icza/screp/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/screp-v${pkgver}-linux-amd64.tar.gz")
sha256sums=('c23b3fbf15dd74754fb5ee05d04bd1ea3fb8867a89c5f8610a16bac832bfaf36')
sha256sums_x86_64=('6331d3969487598ac80e9001091e8eaf6785fd6197770160a350b685fa94f5aa')

package() {
  install -Dm755 "screp" "${pkgdir}/usr/bin/screp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
