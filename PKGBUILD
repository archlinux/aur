# Maintainer: Jose Riha <jose1711 gmail com>
#
pkgname=pospell
pkgver='1.3'
pkgrel=1
pkgdesc="Spellcheck .po files containing reStructuredText translations"
url="https://git.afpy.org/AFPy/pospell"
depends=('hunspell' 'python' 'python-docutils' 'python-polib' 'python-regex' 'python-sphinx-lint')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
license=('MIT')
arch=('any')
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/$pkgname/$pkgname-$pkgver.tar.gz")
sha256sums=('20ebf43ce82b59fcfc3c2e2ad16accaf23a6eab345b25e1aeb33f2fa5010d4a9')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
