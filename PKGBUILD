# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wasmi-bin
pkgver=2.0.6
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
sha256sums_x86_64=('81d44401c701268bfa9893dd254f3104c7a04541b4528e2d321a791a3c6570d6')
sha256sums_aarch64=('e3936938b0b7bbc27706b2abae595698028860156e8df556dfdd65a7fd93697e')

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
