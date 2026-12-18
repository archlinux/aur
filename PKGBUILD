# Contributor: Patrick Mischke

pkgname='python-pyjson5'
_name='pyjson5'
pkgver=2.1.0
pkgrel=1
pkgdesc="A JSON5 serializer and parser library for Python 3 written in Cython."
url="https://github.com/Kijewski/pyjson5"
depends=('cython' 'python-more-itertools')
makedepends=('python-build' 'python-colorama' 'python-docutils' 'python-setuptools' 'python-sphinx' 'python-sphinx-autodoc-typehints' 'python-sphinx_rtd_theme' 'python-wheel')
license=('Apache-2.0' 'MIT')
arch=('any')
source=("https://github.com/Kijewski/pyjson5/archive/refs/tags/v$pkgver.tar.gz" "https://github.com/fastfloat/fast_float/archive/refs/tags/v9.0.1.tar.gz")
sha256sums=('caf57ed2fc8f03ca7bd7473cd584ec51ed11fcdf93bba5513e49094d459aa01f' 'd17f29096a4a05562eff5f9480deac1173ba860c39c44e46e974de7536a5ae8c')

build() {
  cp -r -T fast_float-9.0.1 "$_name-$pkgver/third-party/fast_float"
  cd "$_name-$pkgver"
  python setup.py build
}

package() {
  cd "$_name-$pkgver"
  python setup.py install --prefix=/usr --root="${pkgdir}" --optimize=1 --skip-build
}
