# Maintainer: Octopus118 <idlansdowne at gmail dot com>

pkgname=python-pyromat
_name=${pkgname#python-}
pkgver=3.0.1
pkgrel=1
pkgdesc="Thermodynamic properties in Python"
url="https://github.com/chmarti1/PYroMat"
arch=('any')
license=('GPL-3.0-only')
depends=('python-numpy')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')

source=("git+https://github.com/chmarti1/PYroMat#tag=v$pkgver")
sha256sums=('3143d30e2b0226e39e2943f86a22a35ad39d3365dfef6929f8019ac265fb334e')

build() {
    python -m build -wno "$srcdir" "$srcdir/PYroMat"
}

package() {
    python -m installer -d "$pkgdir" "$srcdir/pyromat-$pkgver-py3-none-any.whl"
}
