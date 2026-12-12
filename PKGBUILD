# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=truehdd-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Inspect and decode Dolby TrueHD bitstreams"
arch=('x86_64' 'aarch64')
url="https://github.com/truehdd/truehdd"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/truehdd-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/truehdd-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('8b8b22c576422dd18f6518002f6dcc1131a9b9874b97e7c3877f77079f9d5176')
sha256sums_aarch64=('e227a4c8bb43cf097cb011d6b4b2cd3d539ff7b78011f0fc5db62adf4baf8b53')

package() {
  install -Dm755 "./truehdd" "${pkgdir}/usr/bin/truehdd"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
