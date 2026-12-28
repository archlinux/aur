# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kividb-bin
pkgver=1.3.1
pkgrel=1
pkgdesc="Multi-threaded Redis and Valkey compatible server with full-text and vector search"
arch=('x86_64' 'aarch64')
url="https://github.com/kividbio/kividb"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kividb-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kividb-linux-aarch64.tar.gz")
sha256sums_x86_64=('0bb879f435da2032a9bb8a9138a138fc857b39ce9db315e2349bef8d3a5557e1')
sha256sums_aarch64=('8d633dd419dcb402b7f7970e637b6ae22181ce18ebc10978e441e5d57c1e28d9')

package() {
  install -Dm755 "kividb/kividb" "${pkgdir}/usr/bin/kividb"
  install -Dm644 "kividb/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
