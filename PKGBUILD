# Maintainer: Benevant Mathew <benevantmathewv@gmail.com>

pkgname=treeweld
pkgver=0.1.0
pkgrel=1
pkgdesc="A merge Tool"
arch=('any')
url="https://pypi.org/project/treeweld/"
license=('LicenseRef-Unknown')
depends=('python' 'tk' 'git')
optdepends=('zenity: native file and folder dialogs')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('3c2d7407055912fca2ae035cb6d96cc2e512bbd6433e257af07352dfb6bbf8fd')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
