# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=caddyui-bin
pkgver=2.78.1
pkgrel=1
pkgdesc="Self-hosted web UI for managing Caddy proxy hosts, redirects and certificates"
arch=('x86_64' 'aarch64')
url="https://github.com/X4Applegate/caddyui"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/caddyui_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/caddyui_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c2e40da4b456245a82b77b1baa67f831bcc1aa83f08dab84fc6dce2872da9ee8')
sha256sums_aarch64=('c9d4c842c7c953479dcf93931e410f8744e560ab4bef9c599046114de87df17f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="caddyui_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="caddyui_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/caddyui" "${pkgdir}/usr/bin/caddyui"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
