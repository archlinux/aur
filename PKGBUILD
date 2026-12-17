# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tdl-next-bin
pkgver=0.2.4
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
sha256sums_x86_64=('990f46f8e7bfbd156c7902e70496274698c3e407a22e5316d4d74bd0e28a9d60')
sha256sums_aarch64=('c8510c35966b7779e539fc1e3216182e98614d1ac6ab8eef1a477636b016e211')

package() {
  install -Dm755 tdln "${pkgdir}/usr/bin/tdln"
  install -Dm644 LICENSE NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
