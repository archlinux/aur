# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kividb-bin
pkgver=1.3.2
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
sha256sums_x86_64=('8e8a812dc1055a6a91a13238d4628f9e267212e313bd9be5fad256e0b34e676f')
sha256sums_aarch64=('94f61514f47213ea2d4b9e833f6b33bf384f11ccf033e7163a3f1b59264dfcb6')

package() {
  install -Dm755 "kividb/kividb" "${pkgdir}/usr/bin/kividb"
  install -Dm644 "kividb/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
