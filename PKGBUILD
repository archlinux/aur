# Maintainer: Cyril <cyrwae[at]hotmail[dot]com>
pkgname=python-reasonable
_name=${pkgname#python-}
pkgver=0.4.4
pkgrel=1
pkgdesc="Python bindings for Reasonable, a reasonably fast OWL 2 RL reasoner"
arch=('x86_64')
url="https://github.com/gtfierro/reasonable"
license=('BSD-3-Clause')
depends=('python' 'python-rdflib')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-maturin')
source=(https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz)
sha256sums=('dac7b568b5e5237ec03250dc35b786a60c32d844a94d691c3bff0b0d86f40fd5')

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
