# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wacrawl-bin
pkgver=0.5.4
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
sha256sums_x86_64=('d98957c5ad79655d805cccc1908415f21390fb6adceade06b11437d3447b4fb4')
sha256sums_aarch64=('9f7b6d3be76b64bbb57da0460814b86ee181e8fe1015ab8c8ad0cda65834a6ba')

package() {
  install -Dm755 "./wacrawl" "${pkgdir}/usr/bin/wacrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
