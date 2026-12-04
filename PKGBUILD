# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bgzip-rs-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Command-line bgzip (blocked gzip) compressor and decompressor written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/informationsea/bgzip-rs"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/bgzip-rs-x86_64-unknown-linux-gnu-v${pkgver}.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/bgzip-rs-aarch64-unknown-linux-gnu-v${pkgver}.zip")
sha256sums_x86_64=('686a17b024d07feb4618e6d451a0c14335a1be67b87bc392f103b5074cc74381')
sha256sums_aarch64=('4f9c25f7435ebcc66e77dae147995c4f9720711e06d103c6f071d4f394b6e446')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="bgzip-rs-x86_64-unknown-linux-gnu-v${pkgver}" ;;
    aarch64) _dir="bgzip-rs-aarch64-unknown-linux-gnu-v${pkgver}" ;;
  esac
  install -Dm755 "${_dir}/bgzip-rs" "${pkgdir}/usr/bin/bgzip-rs"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
