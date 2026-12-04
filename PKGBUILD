# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wasmi-bin
pkgver=2.0.5
pkgrel=1
pkgdesc="Efficient and lightweight WebAssembly interpreter (CLI)"
arch=('x86_64' 'aarch64')
url="https://github.com/wasmi-labs/wasmi"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/wasmi-v${pkgver}-x86_64-linux-full.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/wasmi-v${pkgver}-aarch64-linux-full.tar.xz")
sha256sums_x86_64=('4533dba50f10e14e4741ca0b9c572e1a78403588cea29c59776dc9520ad7fe95')
sha256sums_aarch64=('7a27031cdc00ad2b047f513d80edbf334eb9a7b20c4f535678139c10c74bab48')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="wasmi-v${pkgver}-x86_64-linux-full" ;;
    aarch64) _dir="wasmi-v${pkgver}-aarch64-linux-full" ;;
  esac
  install -Dm755 "${_dir}/wasmi" "${pkgdir}/usr/bin/wasmi"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
