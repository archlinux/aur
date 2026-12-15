# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=fmeta
pkgver=1.2.0
pkgrel=1
pkgdesc="A small package to scan directories and list file metadata in a tabular format."
arch=('any')
url="https://pypi.org/project/fmeta/"
license=('MIT')
depends=('python' 'tk' 'python-pandas')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('0c7e5af9ea0c2fb31877dd89ccc487f574abced76916d0560a4359220b70472a')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
