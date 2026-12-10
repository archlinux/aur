# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aglfn
pkgver=1.7.20191031
pkgrel=1
_commit=4036a9ca80a62f64f9de4f7321a9a045ad0ecfd6
pkgdesc="Adobe Glyph List For New Fonts: glyph names and their Unicode values"
arch=('any')
url="https://github.com/adobe-type-tools/agl-aglfn"
license=('BSD-3-Clause')
source=("${pkgname}-${_commit}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('d6b7f57c5ef3061ce7a65b4001294efcefd27b787548155c48ebaa8569b3d909')

package() {
  cd "agl-aglfn-${_commit}"
  install -Dm644 -t "${pkgdir}/usr/share/${pkgname}" aglfn.txt glyphlist.txt zapfdingbats.txt
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" README.md
  install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
