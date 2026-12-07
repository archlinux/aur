# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=frontier-bin
pkgver=0.123.0
pkgrel=1
pkgdesc="User management platform for identity, access and billing"
arch=('x86_64' 'aarch64')
url="https://github.com/raystack/frontier"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/frontier_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/frontier_Linux_arm64.tar.gz")
sha256sums_x86_64=('6dc90e37b7f1d3464a81d97f00f14f3a3ab2834717c21cee160e4efa72ff9c71')
sha256sums_aarch64=('6501df58cd784d304679597abe5836c4efae8107b4e2a7c08a1383f24f8e21ba')

package() {
  install -Dm755 "frontier" "${pkgdir}/usr/bin/frontier"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
