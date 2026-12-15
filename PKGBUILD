# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=texiva
pkgver=0.4.0
pkgrel=1
pkgdesc="A Text workflow assistant"
arch=('any')
url="https://pypi.org/project/texiva/"
license=('MIT')
depends=('python' 'tk')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('5636338ea5671931973fb4cd2c7d3fc2f4c0594d01ebf25b156c90bb1adff712')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
