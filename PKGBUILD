# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=triviumdb-bin
pkgver=0.9.5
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
sha256sums_x86_64=('7892a4c503f28be967f5a5e20a5d3e81de8caee115e8928627de7fc1631ad11e')
sha256sums_aarch64=('4efe0fade59a7e42e2c7bd97871ae48c13f515b3a27f616fcc291ef73e392631')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="triviumdb-server-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="triviumdb-server-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/triviumdb-server" "${pkgdir}/usr/bin/triviumdb-server"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
