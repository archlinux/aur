# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=caddyui-bin
pkgver=2.70.0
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
sha256sums_x86_64=('0f6e1247bb2e2570a85f90802122b74d02b3720c64255bac57a1b5499da99607')
sha256sums_aarch64=('0d0923716f50fa1d287b98e06a8abcffd49dddad0c43d1bbf6b8cb4127301998')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="caddyui_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="caddyui_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/caddyui" "${pkgdir}/usr/bin/caddyui"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
