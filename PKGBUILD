# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gofer-bin
pkgver=0.30.0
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
sha256sums_x86_64=('5927b99c0a9f528cfd6dfb7814bcdc790be6efffb40f1698681c83a60d7079cc')
sha256sums_aarch64=('b4394e7d37ab9343fa138a895466d8bb61c53644fd8f64fc84be85b5e3a9d6b7')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gofer-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gofer-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/gofer" "${pkgdir}/usr/bin/gofer"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
