# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=rezo
pkgver=1.2.0
pkgrel=1
pkgdesc="Your Resolve workflow assistant"
arch=('any')
url="https://pypi.org/project/rezo/"
license=('MIT')
depends=('python' 'tk' 'python-pandas' 'ffmpeg')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('b3685a3494ea533211a30c7e725009d353e43606f23eb883d8445a523e3c320a')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
