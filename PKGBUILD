# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=quantumpdf
pkgver=1.0.0
pkgrel=1
pkgdesc="QuantumPDF desktop tools for editing, merging, subsetting, decoding, and converting PDFs."
arch=('any')
url="https://pypi.org/project/quantumpdf/"
license=('MIT')
depends=('python' 'tk' 'img2pdf' 'python-pikepdf' 'python-pillow' 'python-pymupdf' 'python-pypdf2')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('7c8997d34ccea58f7be2915ce3ff95da250aac8094291d6c2306b03880e88d6d')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
