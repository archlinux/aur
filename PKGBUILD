# Maintainer: Ondřej Hošek <ondra.hosek@gmail.com>
pkgname=python-egcd
_name=${pkgname#python-}
pkgver=3.0.0
pkgrel=1
pkgdesc="Extended Euclidean algorithm for Python"
arch=("any")
url="https://github.com/lapets/egcd"
license=('MIT')
depends=("python")
makedepends=(python-build python-installer python-wheel)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name//-/_}/${_name//-/_}-$pkgver.tar.gz")
sha256sums=('f070cfcda093df03fe256d8300ffcdc55f2ca109972af63f4d27933d530ef6ed')

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
}
