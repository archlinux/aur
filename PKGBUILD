# Maintainer: Michał Wojdyła < micwoj9292 at gmail dot com >
# Contributor: Mike Swanson <mikeonthecomputer@gmail.com>

pkgname=python-puzpy
pkgver=0.7.0
pkgrel=1
pkgdesc="Python library for reading and writing across lite crossword puzzle .puz files."
arch=('any')
url="https://github.com/alexdej/puzpy"
license=('MIT')
makedepends=('python-build' 'python-installer' 'python-setuptools')
depends=('python')
source=(https://files.pythonhosted.org/packages/source/p/${pkgname/python-/}/${pkgname/python-/}-${pkgver}.tar.gz)
b2sums=('0077f8612820e6dae83026f708db1e1e9cb3e7391b432526946b0ad70c310bb1ac2620d93cb805375a3cdd7b5df48e0ed10595b8b1419fff4c7f9d242a39f995')

build() {
  cd "${pkgname/python-/}-$pkgver"

  python -m build --wheel --no-isolation
}

package() {
  cd "${pkgname/python-/}-$pkgver"

  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/python-puzpy/LICENSE
}
