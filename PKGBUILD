# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentrq-bin
pkgver=0.27.16
pkgrel=1
pkgdesc="Human-in-the-loop realtime task manager for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/agentrq/agentrq"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agentrq_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agentrq_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b58a45645a01545a04524a5e00817bf856ae273013d5a0278f4516318e8e083f')
sha256sums_aarch64=('64456bcce6d1769d1fc1d5f0e00e0f40dc15f656de2e75201d2f5bfcf48d4827')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="agentrq_${pkgver}_linux_amd64" ;;
    aarch64) _dir="agentrq_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/agentrq" "${pkgdir}/usr/bin/agentrq"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
