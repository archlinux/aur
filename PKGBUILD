# Maintainer: Luis Aranguren <pizzaman@hotmail.com>

pkgname=python-oslash
_pkgname=oslash
_name=OSlash
pkgver=3.0.0
pkgrel=1
pkgdesc="OSlash (Ø) is a library for playing with functional programming in Python 3.8+."
arch=('any')
depends=('python>=3.12')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
url="https://github.com/dbrattli/OSlash"
license=('MIT')
options=('!emptydirs' '!strip')
source=(https://github.com/dbrattli/${_name}/archive/refs/tags/oslash-v${pkgver}.tar.gz)
sha256sums=('b53e71fe27845e49d50a68b0f6cfec305df1ff0004003d4ea58a397bc65cabe9')

build() {
  cd "$srcdir/$_name-$_pkgname-v$pkgver"
  python -m build --wheel --no-isolation
}

check(){
    cd "$srcdir"
    pytest
}

package() {
  cd "$srcdir/$_name-$_pkgname-v$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -D -m644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
