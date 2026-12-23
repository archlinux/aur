# Maintainer: Deon Spengler <deon@spengler.co.za>

pkgname=python-cpace
_name=cpace
pkgver=0.1.0
pkgrel=1
pkgdesc="CPace balanced PAKE protocol implementation"
arch=('any')
url="https://github.com/arturpragacz/cpace-py"
license=('Apache-2.0')
depends=('python' 'python-cryptography')
makedepends=('python-build' 'python-installer' 'python-hatchling')
checkdepends=('python-pytest')
source=("https://files.pythonhosted.org/packages/source/c/cpace/$_name-$pkgver.tar.gz")
sha256sums=('049d30b4389c965cb2d98551f2f7361382bfa342afc5d53b6dc16b84a5759ad2')

build() {
    cd "$_name-$pkgver"

    python -m build --wheel --no-isolation
}

check() {
    cd "$_name-$pkgver"

    PYTHONPATH="$PWD/src" python -m pytest
}

package() {
    cd "$_name-$pkgver"

    python -m installer --destdir="$pkgdir" dist/*.whl
}
