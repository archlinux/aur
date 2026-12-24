# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tdl-next-bin
pkgver=0.2.5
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
sha256sums_x86_64=('cfc1f0f6dab7d70ff901e9b2dcc20ebca142fe9abbd26cc4309b12dfc57ea0d5')
sha256sums_aarch64=('61290c836ca3c12ae929ce8bc615ecbd2c40f95ac23ccd0025173055af04f33b')

package() {
  install -Dm755 tdln "${pkgdir}/usr/bin/tdln"
  install -Dm644 LICENSE NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
