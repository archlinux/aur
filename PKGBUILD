# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-gambetta'
pkgdesc='Gambetta typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/gambetta'
license=('custom:ITF-FFL')
source=('Gambetta_Complete.zip::https://api.fontshare.com/v2/fonts/download/gambetta')
sha256sums=('882afb63b58cdf142bc905377e05ea39d1abc4d34cecc03e9ac6413a195a662f')
sha512sums=('354db4b68f0c2321a9b3ad6533ff7dffb7e7686f9f143872591c0dc527b8972c29d9a2108c3ee65f32bdb782d18012cc322042bf25954a3f24e4872f204ed259')
b2sums=('2d47a689c468ee98e3c824f2407b8556e134b79e43ce75a1e3119ba5181d0cfaa7797ae4495119671a6810ed7d0a84a9f130f213d93322a7beb395580a74b67c')

package() {
  install -Dm644 "${srcdir}/Gambetta_Complete/Fonts/TTF/Gambetta-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Gambetta-Variable.ttf"

  install -Dm644 "${srcdir}/Gambetta_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
