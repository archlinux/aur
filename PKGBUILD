# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nysm-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Manage cloud secret manager secrets from the command line"
arch=('x86_64' 'aarch64')
url="https://github.com/endoze/nysm"
license=('MIT')
depends=('glibc' 'libgcc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/nysm-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/nysm-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('bcce3d10a57518acf57f56101fa2165f2472c31ae38d99aae0b5f1ace95944c2')
sha256sums_aarch64=('8d8e90f8f4dedbee9a68fd97f4343d889d7cb569c0a8df035d884f1de2dc5897')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nysm-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="nysm-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/nysm" "${pkgdir}/usr/bin/nysm"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
