# Maintainer: yznnyz <yzniu1@gmail.com>
_module=kthread
pkgname=python-$_module
pkgver=0.2.3
pkgrel=2
pkgdesc="Killable threads in Python"
arch=('any')
url="https://github.com/munshigroup/kthread"
license=('MIT')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/18/9b/aa1b48c3cf6e1a914ee5eee1fed77cd7217fb0a35c07c345da4ec5215cae/${_module}-${pkgver}.tar.gz")
sha256sums=('90e194e6a7ff903040c4133d3ea9037c908c4296bf5f582c7fdcf6325a04f9b4')

build() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_module}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
