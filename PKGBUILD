# Maintainer: Agil Mammadov <mammadovagil@proton.me>
# Contributer: lalala <lalala_233@qq.com>
# Contributer: Ryen Burns <bburns91@gmail.com>
# Contributer: loryeam <loryeam@gmail.com>

pkgname=python-cs50
_module=cs50
pkgver=9.5.1
pkgrel=1
pkgdesc="CS50 library for Python"
url="https://github.com/cs50/python-cs50"
# from https://github.com/cs50/python-cs50/blob/7247c92fdb4832a04d510ad0d31f16f9307ae8fa/setup.py#L13
depends=('python' 'python-flask' 'python-packaging' 'python-sqlalchemy' 'python-sqlparse' 'python-termcolor' 'python-wheel')
makedepends=('python-build' 'python-installer')
license=('GPL-3.0-or-later')
arch=('any')
source=("https://files.pythonhosted.org/packages/source/${_module::1}/$_module/${_module/-/_}-$pkgver.tar.gz")
sha256sums=('9a4d42a10c8d22a452ed6f00f9ef827b8fe87fe3f850031c76d7e897ec511b8e')

build() {
    cd "${srcdir}/${_module}-${pkgver}"
    python setup.py build
}

package() {
    depends+=()
    cd "${srcdir}/${_module}-${pkgver}"
    python setup.py install --root="${pkgdir}" --optimize=1 --skip-build
}
