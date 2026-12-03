# Maintainer: Kogasa <kogasapls at gmail dot com>
pkgname=otf-mlmodern
pkgver=2.0a
pkgrel=1
pkgdesc='Darker Computer Modern serif, sans-serif, monospace and math fonts'
arch=('any')
url='https://ctan.org/pkg/mlmodern'
license=('LPPL-1.3c' 'LicenseRef-GFL')
provides=('ttf-font' "otf-mlmodern-math=${pkgver}")
conflicts=('otf-mlmodern-math')
source=(
  "mlmodern-${pkgver}.zip::https://mirrors.ctan.org/fonts/mlmodern.zip"
  'GUST-FONT-LICENSE-1.0.txt::https://tug.org/fonts/licenses/GUST-FONT-LICENSE.txt'
)
sha256sums=(
  '4ff532770f4a07a105986a0d09725b569af6348f48decc23c6505351fec0493a'
  '49ea6cb9257bbee0a3979c48a774cd221550ac1c20c95549efe45fc99cc18050'
)

package() {
  install -Dm644 -t "${pkgdir}/usr/share/fonts/OTF" mlmodern/otf/*.otf
  install -Dm644 mlmodern/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 GUST-FONT-LICENSE-1.0.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/GUST-FONT-LICENSE-1.0.txt"
  install -Dm644 mlmodern/README \
    "${pkgdir}/usr/share/doc/${pkgname}/README"
}
