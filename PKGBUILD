# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=merry-bin
pkgver=0.2.1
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
sha256sums_x86_64=('3c4597d17b6165cb47618061f1c212051ae47688b899d8081f675d40a1ea04de')
sha256sums_aarch64=('78cb7b71b67c30920277fa60c5e7cebb7c64bddd9e012520a38e2349a5601f21')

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
