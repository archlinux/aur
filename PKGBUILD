# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=meow-rs-bin
pkgver=0.31.0
pkgrel=1
pkgdesc="Rust implementation of the mihomo (Clash Meta) proxy kernel"
arch=('x86_64' 'aarch64')
url="https://github.com/meow-rs/meow-rs"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/meow-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/meow-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f0f82e61d9e9aa4466347ff03e401fdf85851415f12fe35246224678f53aa694')
sha256sums_aarch64=('5be176ef6ed4cd41324119ff2d71b1e3ab51786a798f181e433d85d260494fec')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="meow-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="meow-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/meow-cli" "${pkgdir}/usr/bin/meow-cli"
  install -Dm755 "${_dir}/meow" "${pkgdir}/usr/bin/meow"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
