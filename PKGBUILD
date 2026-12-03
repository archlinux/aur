# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=proxxx-bin
pkgver=0.19.1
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
sha256sums_x86_64=('d1a1a54b7fc8013ece61bffbde5c43247ecb7e2ee31465d0edb49f764ac793cd')
sha256sums_aarch64=('d07ce4fac1473697a64446b39ca270832fc6fa3482ed55a782562dbf7b3dfb57')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="proxxx-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="proxxx-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/proxxx" "${pkgdir}/usr/bin/proxxx"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
