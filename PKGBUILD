# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=donetick-bin
pkgver=1.1.92
pkgrel=1
pkgdesc="Donetick an open-source, user-friendly app for managing tasks and chores, featuring customizable options to help you and others stay organized"
arch=('x86_64' 'aarch64')
url="https://github.com/donetick/donetick"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/donetick/donetick/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/donetick_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/donetick_Linux_arm64.tar.gz")
sha256sums=('20b067f86de375aae6db0f283ab2e65de24d537733b89bd58432c101259d84cf')
sha256sums_x86_64=('cc225b133edd773267881f2a433177236c62552902aa7be75ac39d414709d7e1')
sha256sums_aarch64=('0c64b80db7d9a29eea1266d8d93c6173a52a04e268ef67058c85076d5d1782c4')

package() {
  install -Dm755 "donetick" "${pkgdir}/usr/bin/donetick"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
