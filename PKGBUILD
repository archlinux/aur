# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=fmeta
pkgver=1.1.0
pkgrel=1
pkgdesc="A small package to scan directories and list file metadata in a tabular format."
arch=('any')
url="https://pypi.org/project/fmeta/"
license=('MIT')
depends=('python' 'tk' 'python-pandas')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('13543782f834d36745ab596631e39e158d8b04fbb1ba75a5155a554afc28cbe5')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
