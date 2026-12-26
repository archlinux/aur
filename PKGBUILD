# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scythe-bin
pkgver=0.23.0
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
sha256sums_x86_64=('1d0d397785ed724996458faa60407fa25bff658faab37f3f81799d8a91c247fe')
sha256sums_aarch64=('bae2ac9c5d0575043529f863674191fe445e4114b2c4d7d9b26b894f0b21e31f')

package() {
  install -Dm755 "scythe" "${pkgdir}/usr/bin/scythe"
  install -Dm755 "scythe-pg15-parser" "${pkgdir}/usr/bin/scythe-pg15-parser"
  install -Dm755 "scythe-pg18-parser" "${pkgdir}/usr/bin/scythe-pg18-parser"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
