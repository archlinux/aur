# Maintainer: Benoit Brummer (Trougnouf) <trougnouf@gmail.com>
# Contributor: Łukasz Pożarlik <lpozarlik@gmail.com>
# Contributor: Nicholas Wang <me AT nicho1as DOT wang>

pkgname=('python-timezonefinder')
pkgdesc="python package for finding the timezone of any point on earth (coordinates) offline"
pkgver=9.3.0
pkgrel=1
url="https://github.com/jannikmi/timezonefinder"
license=('MIT')
arch=('any')
depends=('python-h3' 'python-numpy' 'python-cffi' 'python-flatbuffers' 'python-timezonefinder-data')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-poetry-core')
source=("https://github.com/jannikmi/timezonefinder/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('1f5a24e109b89bafff50baa6ea80144498bc2c0e3b0bc1536e3f736b50d3b2d8bb567e20d877a0c7608441dd2a54056b658f2d57b71395f2048614ebb2524131')

build() {
  python -m build --no-isolation --wheel --outdir ${srcdir}/dist/ ${srcdir}/timezonefinder-${pkgver}
}

package() {
  python -m installer --destdir="$pkgdir" ${srcdir}/dist/*.whl
}
