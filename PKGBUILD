# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=faynosync-bin
pkgver=2.12.0
pkgrel=1
pkgdesc="Self-hosted update server for desktop apps"
arch=('x86_64' 'aarch64')
url="https://github.com/ku9nov/faynoSync"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/faynoSync_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('7d677fee2718481e709eb45eb0f9adc2b269b0e137974ca3cde83fe0fa780bd8')
sha256sums_aarch64=('45505bd18a123dcbf364a001ed9a6bfcc280bacd7dae97a90bc0e9de40ff932c')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="faynoSync_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="faynoSync_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/faynoSync" "${pkgdir}/usr/bin/faynoSync"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
