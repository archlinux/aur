# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=proxxx-bin
pkgver=0.20.0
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
sha256sums_x86_64=('056eeef4bb12394ed475ed0d36e6bdaa319742762447b51d13029ef5621eda95')
sha256sums_aarch64=('323ef265bb8aa486b08a3e987922ac4838fcc4736cb3ecfbb8e459d6ff22acf9')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="proxxx-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="proxxx-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/proxxx" "${pkgdir}/usr/bin/proxxx"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
