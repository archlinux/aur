# Maintainer: yznnyz <yzniu1@gmail.com>
_module=matchering
pkgname=python-$_module
pkgver=2.0.6
pkgrel=2
pkgdesc="Audio Matching and Mastering Python Library"
arch=('any')
url="https://github.com/sergree/matchering"
license=('GPL-3.0-only')
depends=('python' 'python-numpy' 'python-scipy' 'python-soundfile' 'python-resampy' 'python-statsmodels')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/13/a2/8dd0e1f3da3a6f4d50d1f06f91117370844edb9e8cce1ff798a7cdc0cece/${_module}-${pkgver}.tar.gz")
sha256sums=('683f5ff76b1a2f1e852c79108cfccfdab4baf901357a97d38555b4da5d5c5a25')

build() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
