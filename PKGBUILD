# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=truehdd-bin
pkgver=0.7.1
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
sha256sums_x86_64=('f342f42b506657da56462854ad5ae827b850084c66dd49bb1d737571f109e112')
sha256sums_aarch64=('eabf4a204d001ee11b62bec22dee4a19e662cba34a690e4a3ef4fca83657f3e8')

package() {
  install -Dm755 "./truehdd" "${pkgdir}/usr/bin/truehdd"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
