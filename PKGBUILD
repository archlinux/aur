# Maintainer: Tony MJ. <tonymj@proton.me>
pkgname=scruple-bin
pkgver=0.0.5
pkgrel=1
pkgdesc="Scruple (XSL / ℈) — minimalist, post-quantum (SQIsign + RandomX) UTXO cryptocurrency node and desktop wallet"
arch=('x86_64')
url="https://github.com/scruple-money/scruple"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('scruple')
conflicts=('scruple')
options=('!strip' '!debug')

source=(
  "${pkgname}-${pkgver}-x86_64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver}/scruple-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
  "SHA256SUMS.txt::${url}/releases/download/v${pkgver}/SHA256SUMS.txt"
)
sha256sums=(
  '8312675ca002c6ca4f04b56f24a6c99c907f364cd4f1783a13c3b0063bb80291'
  'SKIP'
)

package() {
  install -Dm755 "${srcdir}/scruple-v${pkgver}-x86_64-unknown-linux-gnu/scruple" \
    "${pkgdir}/usr/bin/scruple"
  install -Dm755 "${srcdir}/scruple-v${pkgver}-x86_64-unknown-linux-gnu/scruple-gui" \
    "${pkgdir}/usr/bin/scruple-gui"

  install -Dm644 "${srcdir}/scruple-v${pkgver}-x86_64-unknown-linux-gnu/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/scruple-v${pkgver}-x86_64-unknown-linux-gnu/README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${srcdir}/scruple-v${pkgver}-x86_64-unknown-linux-gnu/SPEC.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/SPEC.md"
}
