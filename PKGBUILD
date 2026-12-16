# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=hermesview
pkgver=0.1.0
pkgrel=1
pkgdesc="A local, read-only viewer for Hermes Agent conversations"
arch=('any')
url="https://pypi.org/project/hermesview/"
license=('LicenseRef-Unknown')
depends=('python' 'tk')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('82b1e3def40d2f4eed3ccb756509688b18eec162bb8b8b7ef5fca4c843538158')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
