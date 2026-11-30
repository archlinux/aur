# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=triviumdb-bin
pkgver=0.9.4
pkgrel=1
pkgdesc="Embedded database combining vector search, graph and document metadata"
arch=('x86_64' 'aarch64')
url="https://github.com/Astrmira/TriviumDB"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/triviumdb-server-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/triviumdb-server-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('11bf0019bc3eea391fda3b230e96433e8aa2934cc2132259bf06ce841f1ff5d0')
sha256sums_aarch64=('648a88ad25ad2894cf33558371bbf5c345477e432ca9d8f9f369ee8ba25d95eb')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="triviumdb-server-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="triviumdb-server-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/triviumdb-server" "${pkgdir}/usr/bin/triviumdb-server"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
