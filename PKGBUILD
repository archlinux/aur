# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=remark42-bin
_pkgname=remark42
pkgver=1.18.0
pkgrel=1
pkgdesc="Self-hosted comment engine for websites"
arch=('x86_64' 'aarch64')
url="https://github.com/umputun/remark42"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/remark42.linux-amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/remark42.linux-arm64.tar.gz")
sha256sums_x86_64=('0f7fa39f30e30123bbbeaf2956fc335ea13d7b5d6799cee20060a303be730d9a')
sha256sums_aarch64=('8e1d25d2d3bcd4ba14c35f272b27f0dc5009f16e3660cbc69c81029a81945d85')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "remark42.linux-${_arch}" "${pkgdir}/usr/bin/remark42"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
