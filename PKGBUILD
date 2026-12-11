# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=rezo
pkgver=0.3.0
pkgrel=1
pkgdesc="Your Resolve workflow assistant"
arch=('any')
url="https://pypi.org/project/rezo/"
license=('MIT')
depends=('python' 'tk' 'python-pandas')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('b8a900bcbcbf869e30d7e2afa3fc1bd0f7045e6133d7acbaceca5ab38409b21b')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
