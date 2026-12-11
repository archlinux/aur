# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=postmansub
pkgver=0.4
pkgrel=1
pkgdesc="A small package to sent post requests."
arch=('any')
url="https://pypi.org/project/postmansub/"
license=('MIT')
depends=('python' 'tk' 'python-requests')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('7e3f04050a362d5431b8d7263704dba700a0206299743722ff11d0bec3ac816f')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
