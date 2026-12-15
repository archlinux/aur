# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=postmansub
pkgver=0.5
pkgrel=1
pkgdesc="A small package to sent post requests."
arch=('any')
url="https://pypi.org/project/postmansub/"
license=('MIT')
depends=('python' 'tk' 'python-requests')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('02b624180167412ee6dddf528ab2990231be83337b36934f074bf2dffe7f4442')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
