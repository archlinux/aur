# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=quantumpdf
pkgver=0.3.0
pkgrel=1
pkgdesc="QuantumPDF desktop tools for merging, subsetting, decoding, and converting PDFs."
arch=('any')
url="https://pypi.org/project/quantumpdf/"
license=('MIT')
depends=('python' 'tk' 'img2pdf' 'python-pikepdf' 'python-pillow' 'python-pymupdf' 'python-pypdf2')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('cc319d765b46ca738ea855f69e74fff63bc6d58e670c3937616162a05845c52a')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
