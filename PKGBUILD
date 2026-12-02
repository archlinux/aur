# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=truehdd-bin
pkgver=0.7.0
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
sha256sums_x86_64=('3fe43a0b917f636c70fe9e96bcffa45ca09a68243c9d38c34728606c20dee487')
sha256sums_aarch64=('11a6e771a9b5bcfc560149623cd9d909e2c0963aa7853697858dae0d6cddb722')

package() {
  install -Dm755 "./truehdd" "${pkgdir}/usr/bin/truehdd"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
