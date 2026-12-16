# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=treeweld
pkgver=0.2.0
pkgrel=1
pkgdesc="A merge Tool"
arch=('any')
url="https://pypi.org/project/treeweld/"
license=('LicenseRef-Unknown')
depends=('python' 'tk' 'git')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('5c845429ec8a338a0b3e0302207823dd49ad4011ac48bf61c6f5da5dd49ac814')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
