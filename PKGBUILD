# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nysm-bin
pkgver=0.3.3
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
sha256sums_x86_64=('a416b4fe9eb95d3137616344bdc15bbaf69fc14f0cd31fdb7fd2a028305560e4')
sha256sums_aarch64=('415aa2fdc31c7ab64f931c7a73808c68c7367d42e93ee481c7e63ab2c92850f3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nysm-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="nysm-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/nysm" "${pkgdir}/usr/bin/nysm"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
