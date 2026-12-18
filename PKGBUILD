# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gofer-bin
pkgver=0.28.0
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
sha256sums_x86_64=('f0bf77836c896fad223f5d60c917580e95f9ef1e5d52a530f6d9505cc1a3547a')
sha256sums_aarch64=('3b245f77b4ca5af96bdf63a699ebc5954688e5c856c720c0a1d550c4903b4f2c')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gofer-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gofer-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/gofer" "${pkgdir}/usr/bin/gofer"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
