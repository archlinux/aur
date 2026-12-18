# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kagent-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Cloud Native Agentic AI | Discord: https://bit.ly/kagentdiscord"
arch=('x86_64' 'aarch64')
url="https://github.com/kagent-dev/kagent"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kagent-dev/kagent/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/kagent-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/kagent-linux-arm64")
sha256sums=('3b1ee5b1e14fda40515c18ec2f0796d632e65a20b2aca8f017c654bc26ca77bd')
sha256sums_x86_64=('72f0a3554eab349298ea7214b6910767fcc9f94fcf9450168bd02697cf7ec036')
sha256sums_aarch64=('a509191fa43f3ddf7f3174829f4af7be2206685bb1594e20267e3b4f5f5dcec6')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/kagent"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
