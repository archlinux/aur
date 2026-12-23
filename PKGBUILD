# Maintainer: Jeremy MountainJohnson <jay@jskier.com>
pkgname=python-markitdown-mdzip
_name=mdzip-markitdown
pkgver=0.1.2
pkgrel=1
pkgdesc='MarkItDown plugin for MDZip (.mdz), with the markitdown-mdz document converter'
arch=('any')
url='https://github.com/mdzip-project/mdzip-markitdown'
license=('Apache-2.0')
depends=('python' 'python-markitdown' 'python-mdzip-core')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('python-mammoth: read Word files (.docx)'
            'python-lxml: read Word files (.docx)'
            'python-pptx: read PowerPoint files (.pptx)'
            'python-pandas: read Excel files (.xlsx, .xls)'
            'python-openpyxl: read Excel files (.xlsx)'
            'python-xlrd: read old Excel files (.xls)'
            'python-pdfminer: read PDF files'
            'python-pdfplumber: read tables in PDF files')
provides=("markitdown-mdz=$pkgver")
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('686a0b7e2665a6aa8a0204b25f02166cb445ab841bf1378d3d2b1f66384e5b42')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  # A throwaway install, because MarkItDown finds plugins by entry point.
  python -m venv --system-site-packages --without-pip test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -m unittest discover -s tests -t .
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
