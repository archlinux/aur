# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tdl-next-bin
pkgver=0.2.1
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
sha256sums_x86_64=('fc60edeb4b9c252cbac549d6b340de1ebb4f2f28065eab3c792189d4587cc4a9')
sha256sums_aarch64=('abb1c91e8f6b4cc5c44ebdbef4141cec1ebdb399d9233e479cbb2bf991ef812d')

package() {
  install -Dm755 tdln "${pkgdir}/usr/bin/tdln"
  install -Dm644 LICENSE NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
