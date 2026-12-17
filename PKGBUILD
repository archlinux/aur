# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=calepin-bin
pkgver=0.0.67
pkgrel=1
pkgdesc="Computational notebooks in Typst"
arch=('x86_64' 'aarch64')
url="https://github.com/vincentarelbundock/calepin"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/calepin-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/calepin-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('abc8aaefb0ed5f7f44b449f8e333cd5980f3af6bfe5353628b065958071bf1cf')
sha256sums_aarch64=('5ae3e0f64b9640a525b40d358b0cbadd220d731005010bdc76580e1f0c9ad7b0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="calepin-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="calepin-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/calepin" "${pkgdir}/usr/bin/calepin"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
