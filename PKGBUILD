# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scythe-bin
pkgver=0.21.1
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
sha256sums_x86_64=('580025f01ea303ed7c4fc743f706e28fa50f9280650d52060d0b1a87c52855d1')
sha256sums_aarch64=('229ecf34773027af18f6bd5915a002add9afd6903fc1c190b5496cb999cd885a')

package() {
  install -Dm755 "scythe" "${pkgdir}/usr/bin/scythe"
  install -Dm755 "scythe-pg15-parser" "${pkgdir}/usr/bin/scythe-pg15-parser"
  install -Dm755 "scythe-pg18-parser" "${pkgdir}/usr/bin/scythe-pg18-parser"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
