# Maintainer: yznnyz <yzniu1@gmail.com>
_module=csiread
pkgname=python-$_module
pkgver=1.4.1
pkgrel=2
pkgdesc="A fast channel state information parser for Intel, Atheros, Nexmon, ESP32 and PicoScenes in Python"
arch=('x86_64')
url="https://github.com/citysu/csiread"
license=('MIT')
depends=('glibc' 'python' 'python-numpy')
makedepends=('cython' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/08/4c/94f9d0d788548e6fffbed0491ea7dbc1e83864491e37101c1a2d7cdc9ef4/${_module}-${pkgver}.tar.gz")
sha256sums=('5159c81d160c4fa581acc58944bf29d34d712f40721469125a8573bd0f5bbcb7')

build() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
