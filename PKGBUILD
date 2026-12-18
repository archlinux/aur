# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bbs-go-bin
pkgver=4.4.10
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bbs-go-linux-amd64-g02da0b69.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bbs-go-linux-arm64-g02da0b69.tar.gz")
sha256sums=('230184f60bae2feaf244f10a8bac053c8ff33a183bcc365b4d8b876d2b7f4809')
sha256sums_x86_64=('1d2dc08bc946af2aa23ab41a063aa2c76d6186eeae8c465877b20a26de315a20')
sha256sums_aarch64=('17a407a7dc2307925ae9e64dce07c4487a4c3bdda05d54845c698eeb0ab78211')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="bbs-go-linux-amd64-g02da0b69" ;;
    aarch64) _dir="bbs-go-linux-arm64-g02da0b69" ;;
  esac
  install -Dm755 "${_dir}/bbs-go" "${pkgdir}/usr/bin/bbs-go"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
