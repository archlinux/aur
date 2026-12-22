# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=notcrawl-bin
pkgver=0.7.0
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
sha256sums_x86_64=('90bb26923a25cead4ca5efa2954e208463002bed89969e53478decf1b6ef0100')
sha256sums_aarch64=('c302af045d74de75d3eddffdff1a30089dbc32fa3b3d37ba95755c350d92e3ac')

package() {
  install -Dm755 "./notcrawl" "${pkgdir}/usr/bin/notcrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
