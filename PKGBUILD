# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=proxxx-bin
pkgver=0.21.0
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
sha256sums_x86_64=('17660b63e2ddf524fa14d02a6b65db713b6eb36c6574b282b434dbed0327f9c9')
sha256sums_aarch64=('0bc9163d965ae536d6949f8e18494236c1186bbbfcb51f5a85f31a4c404c7582')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="proxxx-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="proxxx-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/proxxx" "${pkgdir}/usr/bin/proxxx"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
