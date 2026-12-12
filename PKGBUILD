# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=caddyui-bin
pkgver=2.76.3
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
sha256sums_x86_64=('93ea4e0bc40088c0b076a1ab090218939d1eb1c6daefaded351623c141e86b3c')
sha256sums_aarch64=('85bf48a766ced40e6b164348251c13e675a874765c4e5652411046c682c57478')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="caddyui_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="caddyui_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/caddyui" "${pkgdir}/usr/bin/caddyui"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
