# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ffmate-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="Automation layer on top of FFmpeg for video and audio transcoding"
arch=('x86_64' 'aarch64')
url="https://github.com/welovemedia/ffmate"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ffmate_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ffmate_Linux_arm64.tar.gz")
sha256sums_x86_64=('fea6f59a613f43fd072482ac243cd1e72da0acb96e9e4e66545587dc833bcdff')
sha256sums_aarch64=('e7996f99b8147f8ce92b558ec018f67ced071cbc154f28fe493e0c601226149f')

package() {
  install -Dm755 "ffmate" "${pkgdir}/usr/bin/ffmate"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
