# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nysm-bin
pkgver=0.3.2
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
sha256sums_x86_64=('929fb501bbdb5c5ad56f570d1a3736f9b52e39f6fc598e3b51d5b723e2887d5b')
sha256sums_aarch64=('d82f97163b00185d22eec34e2b524a5bd9c4ea369b039ab0fed8c4f6fa051764')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nysm-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="nysm-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/nysm" "${pkgdir}/usr/bin/nysm"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
