# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=notcrawl-bin
pkgver=0.6.14
pkgrel=1
pkgdesc="Local-first Notion crawler into SQLite and Markdown"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/notcrawl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/notcrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/notcrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('768ad225aee890995ac30a2f863d4ce2661fbc6d78d0e824bb19c9e23626fb55')
sha256sums_aarch64=('f8e95a48da56dece1cea22dc9269cb882c7d80f823c74f3348b95fbf40174158')

package() {
  install -Dm755 "./notcrawl" "${pkgdir}/usr/bin/notcrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
