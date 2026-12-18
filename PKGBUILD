# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adrs-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Architectural Decision Record tool"
arch=('x86_64' 'aarch64')
url="https://github.com/joshrotenberg/adrs"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/adrs-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/adrs-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('ec08ac42eb720a6cbeaae444c3efc028c9f8bd9070531ca9d333f56b5e0d8526')
sha256sums_aarch64=('403a73bfa6610b4cdb8b60ed1b9c25ba706d7d7ad63031daf3847a2bf16ff3e9')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="adrs-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="adrs-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/adrs" "${pkgdir}/usr/bin/adrs"
  install -Dm644 "${_dir}/LICENSE-APACHE-2.0" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
