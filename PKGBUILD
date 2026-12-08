# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dfdisk-bin
pkgver=0.2.3
pkgrel=1
pkgdesc="Modern forensic disk imaging, damaged media rescue and evidence management"
arch=('x86_64' 'aarch64')
url="https://github.com/tylerstyle/dfdisk"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dfdisk-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dfdisk-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('70bdd493a36133d960a49f5991f0b1b3a4b44f529db19d9a28bde5ca2c8f7702')
sha256sums_aarch64=('cb4cc7afe01f0cc6f3e263ea30ded099211b6d4adc526a158f6498252a40c335')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="dfdisk-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="dfdisk-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  cd "$_dir"
  install -Dm755 "dfdisk" "${pkgdir}/usr/bin/dfdisk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
