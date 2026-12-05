# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=diffyml-bin
pkgver=1.8.4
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
sha256sums_x86_64=('737a89193407d6c6504ccafd8c0127b98c1ac3f0d9c5997fc943c372678c451f')
sha256sums_aarch64=('adf03339c4c23f04d1d82385c8a0d98195787fb947ae2dc3726385c53faa3139')

package() {
  install -Dm755 "diffyml" "${pkgdir}/usr/bin/diffyml"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
