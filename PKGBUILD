# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-panchang'
pkgdesc='Panchang typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/panchang'
license=('custom:ITF-FFL')
source=('Panchang_Complete.zip::https://api.fontshare.com/v2/fonts/download/panchang')
sha256sums=('81eaa6597b2bd5d8f9b21b793acdfd31c27279fafbb3a21dbf502bfd33860399')
sha512sums=('51db2f20421a571ca9abad35222818e6234000cd3502c6c9abbce2ddec91396a31f990eb5d99acf4ac9b09566775fb680e90417a58edf1c0d33d487d745674b8')
b2sums=('3af7b361ef4ba389bcf295b9bf964ffe628dc47f3aba44e7c7441cffb0cb449254a6268c8f7148489cad57650af9ba9a5250c4c7735512707af4cf1262040ef5')

package() {
  install -Dm644 "${srcdir}/Panchang_Complete/Fonts/TTF/Panchang-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Panchang-Variable.ttf"

  install -Dm644 "${srcdir}/Panchang_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
