# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=discrawl-bin
pkgver=0.24.0
pkgrel=1
pkgdesc="Discord command-line client with a SQLite backend"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/discrawl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/discrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/discrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('012a4c31fd8238ebebdc61ce322ea8e8b29d63b0fa15fbd7f4e9bd62ae2398eb')
sha256sums_aarch64=('e4741ccb0a4f05c444881a9a44f6e276b280a31e108bb7b7069f3c1aac21d85f')

package() {
  install -Dm755 "./discrawl" "${pkgdir}/usr/bin/discrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
