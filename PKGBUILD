# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=quantumpdf
pkgver=1.1.0
pkgrel=1
pkgdesc="QuantumPDF desktop tools for editing, merging, subsetting, decoding, and converting PDFs."
arch=('any')
url="https://pypi.org/project/quantumpdf/"
license=('MIT')
depends=('python' 'tk' 'img2pdf' 'python-pikepdf' 'python-pillow' 'python-pymupdf' 'python-pypdf2')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('24c85c8727639e7b4188be549eef08391efb0d6431ba0350e3371a01baac616b')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
