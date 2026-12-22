# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=compozy-bin
pkgver=0.8.14
pkgrel=1
pkgdesc="An operating system for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/compozy/compozy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/compozy_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/compozy_linux_arm64.tar.gz")
sha256sums_x86_64=('d84d328922d3cdc704e9681a34a25e1b831eb718c49defa2debe9b1851de255c')
sha256sums_aarch64=('b9f75b49ad9ebde8f451f56f86b0858995576cb8a9f517f177a50e9f69d58f08')

package() {
  install -Dm755 "compozy" "${pkgdir}/usr/bin/compozy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
