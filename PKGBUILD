# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=boflink-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Linker for Beacon Object Files"
arch=('x86_64' 'aarch64')
url="https://github.com/MEhrn00/boflink"
license=('BSD-3-Clause')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/boflink-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/boflink-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('1f25cde7dfe1774a30b36df418b6bd54cf30816dc6e4b7a9b2f6a1d7974daae1')
sha256sums_aarch64=('79f8795d3236e2e1ad4fb00086f9eb77290ec1465d978ce62f9faa03096a18a1')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="boflink-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="boflink-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/boflink" "${pkgdir}/usr/bin/boflink"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
