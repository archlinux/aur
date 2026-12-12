# Maintainer: William Tang <galaxyking0419@gmail.com>
# Co-Maintainer: Robert Zhou <meep (dot) aur (at) meepzh (dot) com>

_mayaver=2027

pkgname=maya-arnold
pkgver=5.6.4
pkgrel=1
pkgdesc='Autodesk Maya Arnold Renderer Plugin'
arch=('x86_64')
url='https://arnoldrenderer.com/download/'
license=('custom')
depends=("maya>=${_mayaver}" 'maya<2028')
optdepends=('maya-usd: Universal scene description support'
            'maya-bifrost: Bifrost effects support')

DLAGENTS+=('manual::/usr/bin/echo \ \ Note: Please download the package manually from Autodesk.com')
source=("manual://package.tgz")
b2sums=('13d65265086e4f481bfe0bf15e41a7b03022195c0157411564e730566dfc63ad5c8a8a67776f617e0f0e7081e0aa710e7d6315e5fafc45473392881e34565c5e')

options=(!strip)

prepare() {
    sed -i "s|any .|any /usr/autodesk/maya${_mayaver}/plug-ins/arnold|g" mtoa.mod
}

package() {
    unlink package.tgz
    mkdir -p "$pkgdir/usr/autodesk/maya${_mayaver}/"{modules,plug-ins/arnold}

    mv mtoa.mod "$pkgdir/usr/autodesk/maya${_mayaver}/modules/"
    mv * "$pkgdir/usr/autodesk/maya${_mayaver}/plug-ins/arnold/"
}
