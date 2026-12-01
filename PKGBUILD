# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=octomon-bin
pkgver=0.12.1
pkgrel=1
pkgdesc="Terminal dashboard for network latency, bandwidth and per-process usage"
arch=('x86_64' 'aarch64')
url="https://github.com/securitypedant/octomon"
license=('MIT OR Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/octomon-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/octomon-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('58a3aaa49e236c15bd62dc6e484195e74326787c2015a5100f197278d67dc64c')
sha256sums_aarch64=('b4cb921bd3779b32edd1d96eb856ba48325e066ab84978f56c05c2ec334e8482')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="octomon-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="octomon-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/octomon" "${pkgdir}/usr/bin/octomon"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
