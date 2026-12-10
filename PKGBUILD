# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goldilocks-bin
pkgver=4.16.6
pkgrel=1
pkgdesc="Get your resource requests 'Just Right'"
arch=('x86_64' 'aarch64')
url="https://github.com/FairwindsOps/goldilocks"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/goldilocks_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/goldilocks_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3dc4db83dc84a482c7f6e69d64a13c43441536860ddaf89a7687363d7648c663')
sha256sums_aarch64=('df1ae2f5b4b1b61a04648b40e5ff0a09467878326e5de50f021514cddeed7d1c')

package() {
  install -Dm755 "goldilocks" "${pkgdir}/usr/bin/goldilocks"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
