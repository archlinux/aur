# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zakura-bin
pkgver=1.10.0
pkgrel=1
pkgdesc="Zcash full node"
arch=('x86_64' 'aarch64')
url="https://github.com/zakura-core/zakura"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zakura-core/zakura/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zakurad-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zakurad-v${pkgver}-linux-aarch64.tar.gz")
sha256sums=('f8f096ab5ee815515b5db3c5764754cb2efa38f19e9d93dfe509c09850b2ecc2')
sha256sums_x86_64=('dc5e16d5b53e601f0527eb01bd8f99d9b56e408ccf0a8a557be0af33f1964fb9')
sha256sums_aarch64=('8d2a422d2fd9e7456aa9b909374543667ff451995497be2eb61a0b88d5d19e4a')

package() {
  install -Dm755 "./bin/zakurad" "${pkgdir}/usr/bin/zakurad"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
