# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=consult-llm-bin
pkgver=3.0.44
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
sha256sums_x86_64=('3dde11e46c77e4aace9ebb9dc9f691fee9d453ecc3c34c5754836ca052d5947f')
sha256sums_aarch64=('ee6a91b40a23dea973984f53bc1597aa71bb93c7e1207c109bf458ce30d5cc8a')

package() {
  install -Dm755 "consult-llm" "${pkgdir}/usr/bin/consult-llm"
  install -Dm755 "consult-llm-monitor" "${pkgdir}/usr/bin/consult-llm-monitor"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
