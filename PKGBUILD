# Maintainer: lalala <lalala_233@qq.com>

_name=types-croniter
pkgname=python-${_name}
pkgver=8.0.1.20261229
pkgrel=1
pkgdesc='Typing stubs for croniter'
url='https://github.com/python/typeshed'
arch=('any')
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha256sums=('168052a794ff3d34b0758651183bec63bceb82bd945b3bc577b3b5d3fe820bf1')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
