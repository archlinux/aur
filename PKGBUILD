# Maintainer: William Tang <galaxyking0419@gmail.com>
# Co-Maintainer: Robert Zhou <meep (dot) aur (at) meepzh (dot) com>

_mayaver=2027

pkgname=maya-substance
pkgver=3.1.1
pkgrel=1
pkgdesc='Autodesk Maya Substance Plugin'
arch=('x86_64')
url='https://www.adobe.com/products/substance3d/plugins/substance-in-maya.html'
license=('custom')
depends=("maya>=${_mayaver}" 'maya<2028')
optdepends=('maya-arnold: Arnold renderer support')

DLAGENTS+=('manual::/usr/bin/echo \ \ Note: Please download the package manually from the official website')
source=("manual://AdobeSubstance3DforMaya-${pkgver}-${_mayaver}-linux-x86_64.rpm")
b2sums=('cbc6cfaffad7e2af2a352a259f6119b441d6896e7915bc869d4795bad1ecde56e84fe304c24dd3082435c4768e445daea96f1aaa030f9498fe32f892bb0abbf7')

options=(!strip)

prepare() {
    echo "+ PLATFORM:linux substance3 $pkgver /usr/autodesk/maya$_mayaver/plug-ins/substance3" > opt/Allegorithmic/Substance_in_Maya/$_mayaver/substance3.mod
    echo 'PATH+:=lib' >> opt/Allegorithmic/Substance_in_Maya/$_mayaver/substance3.mod
}

package() {
    mkdir -p "$pkgdir/usr/autodesk/maya$_mayaver/"{modules,plug-ins/substance3}
    mv opt/Allegorithmic/Substance_in_Maya/$_mayaver/substance3.mod "$pkgdir/usr/autodesk/maya$_mayaver/modules/"
    mv opt/Allegorithmic/Substance_in_Maya/$_mayaver/* "$pkgdir/usr/autodesk/maya$_mayaver/plug-ins/substance3/"
}
