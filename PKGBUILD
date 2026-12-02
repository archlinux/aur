# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bragibooks-bin
pkgver=2.4.0
pkgrel=1
pkgdesc="Self-hosted audiobook library organizer with metadata matching and m4b merging"
arch=('x86_64' 'aarch64')
url="https://github.com/djdembeck/bragibooks"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bragibooks_${pkgver}_linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bragibooks_${pkgver}_linux-arm64.tar.gz")
sha256sums_x86_64=('53217ab1c65de03f811c57eaab0ee363bc46a10bc7a2f60a6c1361432840647a')
sha256sums_aarch64=('4e0ba0f534b1febf765768e99e22e945a9319d0482b8de46ce946e2687096a66')

package() {
  install -Dm755 "bragibooks" "${pkgdir}/usr/bin/bragibooks"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
