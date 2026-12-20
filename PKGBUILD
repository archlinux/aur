# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=qttinysa
pkgver=2.0.3
pkgrel=1
pkgdesc="Graphical interface for tinySA and tinySA Ultra spectrum analysers"
arch=('any')
url="https://github.com/g4ixt/QtTinySA"
license=('GPL-3.0-or-later')
depends=('pyside6' 'python' 'python-colorama' 'python-numpy' 'python-pillow' 'python-platformdirs' 'python-pyqtgraph'
         'python-pyserial' 'qt6-declarative' 'qt6-graphs' 'qt6-tools' 'sh')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "${pkgname}.desktop"
        "${pkgname}.sh")
sha256sums=('0dfbdd65e2cbc74b824217eebb04ae634d62c8049957ad3e28f178e168378207'
            '565a91716b5500b4da642b613d96f4fd36c6747e87432d3e18b7307b8e86c3e1'
            'd32c220ae545a5f4782c2e9cee6e7e37557eed874666cb814776630d1be2bd40')

package() {
  install -Dm755 "${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
  cd "QtTinySA-${pkgver}"
  install -Dm644 src/QtTinySA.py src/QtTinyResources.py src/QtTSAprefs.db src/tinySAsmall.png \
    -t "${pkgdir}/usr/share/${pkgname}"
  install -Dm644 src/modules/* -t "${pkgdir}/usr/share/${pkgname}/modules"
  python -m compileall -q -s "${pkgdir}" "${pkgdir}/usr/share/${pkgname}"
  install -Dm644 src/tinySAsmall.png "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
  install -Dm644 README.md changelog.txt -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 frequency_lists/*.csv -t "${pkgdir}/usr/share/doc/${pkgname}/frequency_lists"
}
