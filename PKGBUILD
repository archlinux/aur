# Maintainer: Hunter <leij49456@gmail.com>

pkgname=occam-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Dependency-aware minimizer for multi-statement SQL'
arch=('x86_64')
url='https://github.com/lei-jia-xing/occam'
license=('MIT')
depends=('glibc' 'gmp')
optdepends=('duckdb: native DuckDB result oracle')
provides=('occam')
conflicts=('occam')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/occam-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('0efb821ae2876e8c7b3cc575c2c17d6411da2554753f4ea4673f02846fea6e55')

package() {
  install -Dm755 "${srcdir}/occam" "${pkgdir}/usr/bin/occam"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
