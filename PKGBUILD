# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cloofy-bin
pkgver=0.5.4
pkgrel=1
pkgdesc="Spotify and YouTube Music client that plays on its own, with Home, Spotify's DJ, synced lyrics"
arch=('x86_64' 'aarch64')
url="https://github.com/parda21/cloofy"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc' 'libpulse')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cloofy-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cloofy-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('27e66d14be5c230e061c84d5697454926a01c47d77f3a74d3f494e4d6318978f')
sha256sums_aarch64=('ee206bc2544a3c58b73a65d7acfc71447034d88283f9228ba4bc4f42a6970323')

package() {
  install -Dm755 "cloofy" "${pkgdir}/usr/bin/cloofy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
