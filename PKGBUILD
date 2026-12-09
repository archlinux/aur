# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ffmate-bin
pkgver=2.3.0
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
sha256sums_x86_64=('e2f6f1d473b7ce96a38c48fa1866ac126d6997948ddf4a53ecf70eafd6b5e4c3')
sha256sums_aarch64=('d5d0e9b1f4f7922649406e5fc411136d5f84cd1239bc7d5830d6a9844840e4f4')

package() {
  install -Dm755 "ffmate" "${pkgdir}/usr/bin/ffmate"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
