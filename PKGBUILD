# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tdl-next-bin
pkgver=0.2.6
pkgrel=1
pkgdesc="Resumable Telegram downloader, uploader and exporter with a CLI and full-screen TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/beautifulrem/tdl-next"
license=('AGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tdln_Linux_64bit.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tdln_Linux_arm64.tar.gz")
sha256sums_x86_64=('ecf710d8ca85213676324d771f354498a16511628eebf54cf835f8d8050fc7e8')
sha256sums_aarch64=('b5cbb28177a6db28d0359608d7e36721f8a1fd93894ab3f753b7f26f3a1368d2')

package() {
  install -Dm755 tdln "${pkgdir}/usr/bin/tdln"
  install -Dm644 LICENSE NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
