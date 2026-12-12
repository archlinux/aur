# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=rezo
pkgver=1.0.0
pkgrel=1
pkgdesc="Your Resolve workflow assistant"
arch=('any')
url="https://pypi.org/project/rezo/"
license=('MIT')
depends=('python' 'tk' 'python-pandas' 'ffmpeg')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('98f87b66836eaea96b61af34488a07e31dd7876dc192f726aa6c7550c915535f')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
