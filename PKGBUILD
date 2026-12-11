# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=dircomply
pkgver=1.3.0
pkgrel=1
pkgdesc="Compare the files between two project folders."
arch=('any')
url="https://pypi.org/project/dircomply/"
license=('MIT')
depends=('python' 'tk')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('86acf9b7943feadd6b80e5c3da4479573338ad9bc7c6c1d7ccbd807ec258b206')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
