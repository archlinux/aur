# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=texiva
pkgver=0.3.0
pkgrel=1
pkgdesc="A Text workflow assistant"
arch=('any')
url="https://pypi.org/project/texiva/"
license=('MIT')
depends=('python' 'tk')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('897231c010efaeec0b03d2bada8b10ab9b012ac162154dbf8ac11b75771fe731')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
