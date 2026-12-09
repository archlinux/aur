# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=doc-scraper-bin
pkgver=2.30.0
pkgrel=1
pkgdesc="Scrape documentation sites into clean Markdown for LLM ingestion"
arch=('x86_64' 'aarch64')
url="https://github.com/Sriram-PR/doc-scraper"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/doc-scraper_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/doc-scraper_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f2a420b4e77e684193540609a9a625ae8297dffc94b142641ff7448658e18a11')
sha256sums_aarch64=('d593accceefc8021ad1a7c297e1dcf0b96f6a4fda642aacbd4b325a5a35d3764')

package() {
  install -Dm755 "doc-scraper" "${pkgdir}/usr/bin/doc-scraper"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
