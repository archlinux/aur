# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=consult-llm-bin
pkgver=3.0.41
pkgrel=1
pkgdesc="Get a second opinion from another AI model"
arch=('x86_64' 'aarch64')
url="https://github.com/raine/consult-llm"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/raine/consult-llm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/consult-llm-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/consult-llm-linux-arm64.tar.gz")
sha256sums=('dfc0be306ac621b63914bf0f4854538a2e0a8d09ad24f20e7edd9a80ece241b2')
sha256sums_x86_64=('adb83b98b5e242ec0eb8ca9725af754678fb9ad7fb4f728ea548746c73219965')
sha256sums_aarch64=('4b8f576c9bfa9eb7e051f1732743525614fea744337dfba292b77ad9c82ab306')

package() {
  install -Dm755 "consult-llm" "${pkgdir}/usr/bin/consult-llm"
  install -Dm755 "consult-llm-monitor" "${pkgdir}/usr/bin/consult-llm-monitor"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
