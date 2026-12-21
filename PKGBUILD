# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=caddyui-bin
pkgver=2.78.3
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
sha256sums_x86_64=('385198f61983cc93d064b16b4646b912dd86e621c1738b07ddf5386c52fc2834')
sha256sums_aarch64=('7be3eb09779a960e62534de579a603fb526c0e15b7114e021d4a5a6143a97fc2')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="caddyui_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="caddyui_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/caddyui" "${pkgdir}/usr/bin/caddyui"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
