# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gofer-bin
pkgver=0.31.0
pkgrel=1
pkgdesc="Self-hosted multi-account email client with JMAP, IMAP, Gmail and Outlook support"
arch=('x86_64' 'aarch64')
url="https://github.com/cristianadrielbraun/gofer"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gofer-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gofer-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('836d253f09d7ad3da1520801c6c2292eaa6c15a0e5d78f25a5fe8be9abbb6b3e')
sha256sums_aarch64=('4f3dfdcfa7d0b88b689e5cb8cdd88e93cff666619a6776db10f97c29ddaeeacd')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gofer-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gofer-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/gofer" "${pkgdir}/usr/bin/gofer"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
