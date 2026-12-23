# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wacrawl-bin
pkgver=0.6.0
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
sha256sums_x86_64=('a2ff9d1c76a2186234ad8a335cce6dacbfd38bc31baf3f0d633ae2cf59803d26')
sha256sums_aarch64=('0d08b75c720a3ecfb77c8718790982aabc9f4d9362bfb8ba034f2025e2d57a77')

package() {
  install -Dm755 "./wacrawl" "${pkgdir}/usr/bin/wacrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
