# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=octomon-bin
pkgver=0.12.2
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
sha256sums_x86_64=('ef6c873a213ac8978cf73b504f121500992c72e8c6d240bfb6468ce374959c8d')
sha256sums_aarch64=('7b589b4387a30329d664ef2fb1a926c599ce90d272020c60216c2085a847d787')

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
