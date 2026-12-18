# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=meow-rs-bin
pkgver=0.32.0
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
sha256sums_x86_64=('650e8e41a005f9ee71ca34505b8b046ba2898cbc686584dd2075580245b55e56')
sha256sums_aarch64=('512d96e01cf8770a6bc4ae2f3ade391d743bf16eda63675117f094c5bbb59c7a')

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
