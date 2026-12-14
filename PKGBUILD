# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-erode'
pkgdesc='Erode typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/erode'
license=('custom:ITF-FFL')
source=('Erode_Complete.zip::https://api.fontshare.com/v2/fonts/download/erode')
sha256sums=('c225dfd6bb8e32166a520a04048ccea954718ab92a40d0da2cdca431a809b606')
sha512sums=('1defa2d29ed6c530d24cde2a0e11fdedebec1ea52db4ab1b49db06abe16a6b7e33fd0ee39a85c6ce4481faa586b88682700ebae95018cca852ed4bc6ca5f7ce6')
b2sums=('e2e34af7415590930f6bb0a4c70c3b1d332196f913b06125384c5cd539016edca4ff61d9a9464a84bdfa0352addc26a065fe38f21e241754f569af54366cfcf1')

package() {
  install -Dm644 "${srcdir}/Erode_Complete/Fonts/TTF/Erode-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Erode-Variable.ttf"

  install -Dm644 "${srcdir}/Erode_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
