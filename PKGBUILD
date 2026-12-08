# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=run-o11y-run-bin
pkgver=0.15.1
pkgrel=1
pkgdesc="Run a local observability stack (traces, metrics, logs) from a single binary"
arch=('x86_64' 'aarch64')
url="https://github.com/krzko/run-o11y-run"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/run-o11y-run_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/run-o11y-run_linux_arm64.tar.gz")
sha256sums_x86_64=('21872de7e6ca18f5ca8b7f715f1b769c517ded94e35cb4b269f825863acfa91f')
sha256sums_aarch64=('8929263bde0e30f21dd698e488e50eac029bf0500b7b2f7f03dd470d4c3ff7b8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="run-o11y-run_linux_amd64" ;;
    aarch64) _dir="run-o11y-run_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/run-o11y-run" "${pkgdir}/usr/bin/run-o11y-run"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
