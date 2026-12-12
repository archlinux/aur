# Maintainer: Tony MJ. <tonymj@proton.me>

# Upstream signs releases with PGP key:
#   Fingerprint: 5D253CCE56A9C4D771F07181017B5EE0BF31899A
#   (Barry Deen <barrydeen@protonmail.com>)
#   See: https://github.com/scruple-money/scruple/blob/master/SECURITY.md
#
# Before building for the first time, import the key:
#   curl -fsSLO https://github.com/barrydeen.gpg
#   gpg --import barrydeen.gpg
#   gpg --fingerprint barrydeen@protonmail.com  # verify fingerprint

pkgname=scruple-bin
pkgver=0.0.7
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
  "SHA256SUMS.txt.asc::${url}/releases/download/v${pkgver}/SHA256SUMS.txt.asc"
)
sha256sums=(
  '2dbf25a81fc386fcda0fc2d8cf9a8a26376a7def7757eed71671279b56ac2d02'
  'SKIP'
  'SKIP'
)
validpgpkeys=(
  '5D253CCE56A9C4D771F07181017B5EE0BF31899A'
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

