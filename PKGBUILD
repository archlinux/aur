# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scythe-bin
pkgver=0.22.2
pkgrel=1
pkgdesc="SQL formatting, linting and security auditing"
arch=('x86_64' 'aarch64')
url="https://github.com/goldziher/scythe"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/scythe-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/scythe-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b904827f5fdd7f1bc562a1e7dc8f6221731c4bdab79ad21a3a32ab1776baf356')
sha256sums_aarch64=('bd89ee87f49c22bf5d49fc7f34822c9fb0dade3f68f4d53429be297b9e23d326')

package() {
  install -Dm755 "scythe" "${pkgdir}/usr/bin/scythe"
  install -Dm755 "scythe-pg15-parser" "${pkgdir}/usr/bin/scythe-pg15-parser"
  install -Dm755 "scythe-pg18-parser" "${pkgdir}/usr/bin/scythe-pg18-parser"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
