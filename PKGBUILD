# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scribblers-bin
pkgver=0.9.14
pkgrel=1
pkgdesc="Self-hosted multiplayer drawing and guessing game server"
arch=('x86_64')
url="https://github.com/scribble-rs/scribble.rs"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/scribble-rs/scribble.rs/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/scribblers-linux-x64")
sha256sums=('7303c9a9537e604d574d53f62ad8c0b742635c646d58de28ad826b2c230601c6')
sha256sums_x86_64=('7d714b05353bb5c50e233f18f864bf72dbcd0cb2b95b5af8377cc40525ef1ec4')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/scribblers"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
