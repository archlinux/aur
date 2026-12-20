# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentrq-bin
pkgver=0.27.13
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
sha256sums_x86_64=('9298ab5468d0b6133cc538fd4e1fc10a2ac5a9476a7cdeaeded7c90ebd2f094f')
sha256sums_aarch64=('62d0aedf90bfce63b342959dc73f8c328a56441583ef880d00ee1f881ee77404')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="agentrq_${pkgver}_linux_amd64" ;;
    aarch64) _dir="agentrq_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/agentrq" "${pkgdir}/usr/bin/agentrq"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
