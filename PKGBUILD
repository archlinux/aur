# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=merry-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="Lightweight terminal coding agent with a CLI and TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/locez/merry"
license=('MIT OR Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/merry-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/merry-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('b2e2a693f1e2184fee4aebb1473976f8719dcb731967181b35e55573ff3e4a54')
sha256sums_aarch64=('8acc27601451a09dcd5430470c129d845494b8c434567db5d6083f0f3956e354')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="merry-v${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="merry-v${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/merry" "${pkgdir}/usr/bin/merry"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
