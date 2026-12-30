# Maintainer: lalala <lalala_233@qq.com>

_name=types-python-xlib
pkgname=python-${_name}
pkgver=0.33.0.20261229
pkgrel=1
pkgdesc='Typing stubs for python-xlib'
url='https://github.com/python/typeshed'
arch=('any')
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${_name:0:1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha256sums=('de1ee4b26de885f05785651eac26c4273d995bbce97c0736d70c8f91b7f5d556')

build() {
  cd ${_name//-/_}-${pkgver}
  python -m build --wheel --no-isolation
}

package() {
  cd ${_name//-/_}-${pkgver}
  python -m installer --destdir="$pkgdir" dist/*.whl
}
