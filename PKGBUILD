# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bbs-go-bin
pkgver=4.4.9
pkgrel=1
pkgdesc="A lightweight community and Q&A platform for forums, knowledge bases, and discussions"
arch=('x86_64' 'aarch64')
url="https://github.com/mlogclub/bbs-go"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mlogclub/bbs-go/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bbs-go-linux-amd64-g23f365d3.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bbs-go-linux-arm64-g23f365d3.tar.gz")
sha256sums=('230184f60bae2feaf244f10a8bac053c8ff33a183bcc365b4d8b876d2b7f4809')
sha256sums_x86_64=('507c441a52a0adaa474a8f972be046998a728f2668644e7f50906ab105346702')
sha256sums_aarch64=('2bcf1d307448603c02cd542adc544eea0dd30492343023e4aac50b73fb76dd85')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="bbs-go-linux-amd64-g23f365d3" ;;
    aarch64) _dir="bbs-go-linux-arm64-g23f365d3" ;;
  esac
  install -Dm755 "${_dir}/bbs-go" "${pkgdir}/usr/bin/bbs-go"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
