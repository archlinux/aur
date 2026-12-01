# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tiza-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Draw on top of code in your terminal to explain, debug and teach"
arch=('x86_64')
url="https://github.com/luiscarlosjayk/tiza"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tiza-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d003fae13c178a986026f43c468404d5ad219fa144e70170a03d6ffe5f4f2698')

package() {
  install -Dm755 "tiza-v${pkgver}-x86_64-unknown-linux-gnu/tiza" "${pkgdir}/usr/bin/tiza"
  install -Dm644 "tiza-v${pkgver}-x86_64-unknown-linux-gnu/LICENSE-libwebp.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "tiza-v${pkgver}-x86_64-unknown-linux-gnu/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "tiza-v${pkgver}-x86_64-unknown-linux-gnu/LICENSE-TizaSymbols-DejaVu.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "tiza-v${pkgver}-x86_64-unknown-linux-gnu/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "tiza-v${pkgver}-x86_64-unknown-linux-gnu/LICENSE-JetBrainsMono-OFL.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "tiza-v${pkgver}-x86_64-unknown-linux-gnu/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
