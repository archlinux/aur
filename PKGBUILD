# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tdl-next-bin
pkgver=0.1.6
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
sha256sums_x86_64=('85d5d708980f010aef6e8b66d7f670d362e11a928ae2fa5116bb84cddfe1a39e')
sha256sums_aarch64=('27473a8e5993dac2ab74b1174a8220d838411dd9e19e35aa63940139b62b0b45')

package() {
  install -Dm755 tdln "${pkgdir}/usr/bin/tdln"
  install -Dm644 LICENSE NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
