# Maintainer: Radu Potop <radu at wooptoo dot com>
# Contributor: hawkeye116477 <hawkeye116477 at gmail dot com>
# Contributor: Daniel Peukert <daniel@peukert.cc>

_name='PySimpleGUI'
pkgname='python-pysimplegui'
pkgver=6.5
pkgrel=1
pkgdesc='Create GUIs using Python, quickly and easily'
arch=('any')
license=('LGPL-3.0-or-later')
url='https://github.com/PySimpleGUI/PySimpleGUI'
depends=('python' 'tk')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest-runner')
source=("${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('c06909c75fe6522286176d42c04b30a9fcfca730a9096503e60c0cc3e9872270')

build() {
    cd "${_name}-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_name}-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
