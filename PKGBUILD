# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=dircomply
pkgver=1.4.0
pkgrel=1
pkgdesc="Compare the files between two project folders."
arch=('any')
url="https://pypi.org/project/dircomply/"
license=('MIT')
depends=('python' 'tk')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('20c9e60b4a507b860f7fd4165071ce7721b0ff31b306509f7aecbda3d2fa55d3')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
