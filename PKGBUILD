# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=revmux-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Supervised, auditable multi-agent code review"
arch=('x86_64' 'aarch64')
url="https://github.com/umputun/revmux"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/revmux_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/revmux_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('40bb1ebc7b041256265697bae07dd8b1c81364f03db631711a2c422ecfd786e0')
sha256sums_aarch64=('811249d899467a0acb44be4ef5d09002219001b11a0e0ee970b5c28f322a5582')

package() {
  install -Dm755 "revmux" "${pkgdir}/usr/bin/revmux"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
