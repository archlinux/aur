# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zeroid-bin
pkgver=1.48.0
pkgrel=1
pkgdesc="Identity management for autonomous AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/highflame-ai/zeroid"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zeroid_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zeroid_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('0921ac0c276414c05cb777f8adf830e22dcb439eb7fa85950d6fe5e3003c6654')
sha256sums_aarch64=('e5a1427fda45f9dfdf532c4b254ad784df99fa5652c9de3f19e59ecf3354f570')

package() {
  install -Dm755 "zeroid" "${pkgdir}/usr/bin/zeroid"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
