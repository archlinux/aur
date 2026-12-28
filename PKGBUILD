# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=oxysol-bin
pkgver=0.8.164
pkgrel=1
pkgdesc="Solitaire collection with Klondike, Spider, FreeCell, Pyramid and more"
arch=('x86_64' 'aarch64')
url="https://github.com/beoArcha/oXyFlow.Solitaire"
license=('MIT' 'OFL-1.1')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/oxysol-v${pkgver}-x86_64-unknown-linux-musl-portable.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/oxysol-v${pkgver}-aarch64-unknown-linux-musl-portable.tar.gz")
sha256sums_x86_64=('3bec7f2f37897d80f1688f9c81adbcda0c2e2e73651cdc6400ac958297855a20')
sha256sums_aarch64=('7511bd0711cb78e35c85f7a45fec5ba5d2adb986d9206572d4e49d57b1fcba67')

package() {
  cd "oxysol-v${pkgver}-${CARCH}-unknown-linux-musl-portable"
  install -Dm755 "oxysol" -t "${pkgdir}/usr/bin"
  install -Dm644 "fonts/oXySolMono-Regular.ttf" -t "${pkgdir}/usr/share/fonts/${pkgname%-bin}"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "THIRD-PARTY-LICENSES.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "fonts/OFL.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "fonts/NOTICE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
