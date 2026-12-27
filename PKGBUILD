# Maintainer: Cyril <cyrwae[at]hotmail[dot]com>
pkgname=python-pyshifty
_name=${pkgname#python-}
pkgver=0.7.0
pkgrel=1
pkgdesc="Python bindings for the shifty SHACL engine"
arch=('x86_64')
url="https://github.com/gtfierro/shifty"
license=('BSD-3-Clause')
depends=('python')
optdepends=('python-rdflib: rdflib integration')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-maturin')
source=(https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz)
sha256sums=('d775d67c2b10a725b15ce94ea090e9ba1ccadd88b7f68d5e05472ba0ad969b18')

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    find "$pkgdir" -path '*/sboms/*.cyclonedx.json' -exec sed -i "s|$srcdir|.|g" {} +
}
