# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pixivbiu-bin
pkgver=3.2.3
pkgrel=1
pkgdesc="Pixiv browsing and download client with a web UI"
arch=('x86_64' 'aarch64')
url="https://github.com/txperl/PixivBiu"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/PixivBiu_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/PixivBiu_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a41eb5f776f725bc9afb6e3b90ae212b90d080d300ad353918792196b8f6b1cb')
sha256sums_aarch64=('55cb497570cdb1cdf07b8d69502e5a3f8604234a2f793424419302c955525eae')

package() {
  install -Dm755 "pixivbiu" "${pkgdir}/usr/bin/pixivbiu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
