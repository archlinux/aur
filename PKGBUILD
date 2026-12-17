# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kividb-bin
pkgver=1.3.0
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
sha256sums_x86_64=('483106c7fef792ab41fe4305584031b07c50df4f43b500253f9801ce2eb4c102')
sha256sums_aarch64=('262dad784fd14811355d8371b0610c3691c5cbe34dea709cad0cd18f2eb5eaee')

package() {
  install -Dm755 "kividb/kividb" "${pkgdir}/usr/bin/kividb"
  install -Dm644 "kividb/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
