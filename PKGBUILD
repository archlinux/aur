# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=rezo
pkgver=1.1.0
pkgrel=1
pkgdesc="Your Resolve workflow assistant"
arch=('any')
url="https://pypi.org/project/rezo/"
license=('MIT')
depends=('python' 'tk' 'python-pandas' 'ffmpeg')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('482948aeca92be1fa1902b77362aa5558b51441147cf7da6c8b000610ace98fe')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
