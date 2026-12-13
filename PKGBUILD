# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gofer-bin
pkgver=0.27.0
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
sha256sums_x86_64=('6a8fe1c019e56f35818204e4246ce37f302850c9e8c68f92892daabacc3104f1')
sha256sums_aarch64=('929f9f6e62678b06d6a3d6b7368eeae22fdd61e9aa4b96bc51614e91285c4f5d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gofer-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gofer-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/gofer" "${pkgdir}/usr/bin/gofer"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
