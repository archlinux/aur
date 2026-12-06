# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wacrawl-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="Archive and search your WhatsApp history locally"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/wacrawl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wacrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wacrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('592d0b0041789a40ea5efdb88594dc3ef0673282723fa5d3ad8581e0da45bec7')
sha256sums_aarch64=('3d5bc409f03cd46838862d51613d3d8a94eb33deeb72f23cc20c523238a0c057')

package() {
  install -Dm755 "./wacrawl" "${pkgdir}/usr/bin/wacrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
