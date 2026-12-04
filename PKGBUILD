# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=proxxx-bin
pkgver=0.19.2
pkgrel=1
pkgdesc="TUI and CLI for Proxmox VE and Proxmox Backup Server"
arch=('x86_64' 'aarch64')
url="https://github.com/fabriziosalmi/proxxx"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/proxxx-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/proxxx-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('9d76fa7a7f9b318c03568efc86bedfa0a74df9ef940ab0cc420634e0be423f9e')
sha256sums_aarch64=('18dad461357ccbc508a6ae0cb1e3ed009ebad6a69a427292cdf480f91536deab')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="proxxx-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="proxxx-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/proxxx" "${pkgdir}/usr/bin/proxxx"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
