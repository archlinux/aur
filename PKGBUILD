# Maintainer: Morgenstern <charles [at] charlesbwise [dot] com> 

pkgname=puddletag
pkgver=3.0.0
pkgrel=2
pkgdesc='An audio tag editor for GNU/Linux'
url="https://docs.${pkgname}.net/"
license=('GPL-3.0-or-later')
arch=('any')
depends=('python-distro'
         'python-mutagen'
         'python-pyparsing'
         'python-pyqt6'
         'python-send2trash'
         'python-unidecode'
         'qt6-svg')
makedepends=('python-build'
             'python-installer'
             'python-setuptools'
             'python-wheel')
optdepends=('python-pyacoustid: AcoustID support'
            'chromaprint: AcoustID support'
            'quodlibet: QuodLibet library support')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/${pkgname}/${pkgname}/archive/${pkgver}.tar.gz")
sha512sums=('dc4abc475884a955f200ef073def4cdda5e428bd311c1a4aed1f680d87d657c538a7c7e87336c1c4c1381b9702cc3a441c800b385f761acb30f3e03b2d2435a1')

build() {
  cd "${pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
}
