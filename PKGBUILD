# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=oxysol-bin
pkgver=0.6.101
pkgrel=1
pkgdesc="Solitaire collection with Klondike, Spider, FreeCell, Pyramid and more"
arch=('x86_64' 'aarch64')
url="https://github.com/beoArcha/oXyFlow.Solitaire"
license=('MIT' 'OFL-1.1')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/oxysol-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/oxysol-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('6c1ae30949fa130923a070e98e8722427a496115a19a2d761a567d843745c25d')
sha256sums_aarch64=('70eb3f6833548b2b4049f9376483b673b27dc0916de4ffe31107be057df100a5')

package() {
  cd "oxysol-v${pkgver}-${CARCH}-unknown-linux-musl"
  install -Dm755 "oxysol" -t "${pkgdir}/usr/bin"
  install -Dm644 "fonts/oXySolMono-Regular.ttf" -t "${pkgdir}/usr/share/fonts/${pkgname%-bin}"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "THIRD-PARTY-LICENSES.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "fonts/OFL.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "fonts/NOTICE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
