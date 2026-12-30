# Maintainer: lalala <lalala_233@qq.com>

_name=types-polib
pkgname=python-${_name}
pkgver=1.2.0.20261229
pkgrel=1
pkgdesc='Typing stubs for polib.'
url='https://github.com/python/typeshed'
arch=('any')
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha256sums=('ff49cc767d3cc06a2d1962dcbb45a71632ce9c9c53a943e7b8dab2ea75040432')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
