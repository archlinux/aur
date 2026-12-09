# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=diffyml-bin
pkgver=1.8.5
pkgrel=1
pkgdesc="Fast structural YAML diff tool"
arch=('x86_64' 'aarch64')
url="https://github.com/szhekpisov/diffyml"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/diffyml_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/diffyml_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e303c423e239166f4764ea4d116fad4efb4ff9f0862d52b0a9020b2c01aab298')
sha256sums_aarch64=('3e0c1d2cba6a91c8432847445defbb9beb59df721d57ea13d4a4986ac2def9d9')

package() {
  install -Dm755 "diffyml" "${pkgdir}/usr/bin/diffyml"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
