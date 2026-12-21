# Maintainer: devome <evinedeng@hotmail.com>

_pipname=dataclass_click
_pkgname=${_pipname//_/-}
pkgname="python-${_pkgname}"
pkgver=1.0.4
pkgrel=1
pkgdesc="Use PEP 593 annotations to define click options and arguments"
arch=('any')
url="https://github.com/couling/${_pkgname}"
license=('BSD-3-Clause')
depends=('python' 'python-click')
makedepends=('python-build' 'python-installer' 'python-poetry-core' 'python-wheel')
checkdepends=('python-pytest')
# tests are not shipped in the PyPI sdist; the upstream tag tarball provides them
source=("${_pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_pipname::1}/${_pipname}/${_pipname}-${pkgver}.tar.gz"
        "${_pkgname}-${pkgver}-tests.tar.gz::https://github.com/couling/${_pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('10e7de638dd9e68ae9abd5086f61d8ddee42b1873a70f5fd9fd2167856afac11'
            'b07bc2349e75d93fc5699ebf80f6d910e93e9920328d52f767dc257602041269')

build() {
    cd "${_pipname}-${pkgver}"
    python -m build --wheel --no-isolation
}

check() {
    cd "${_pkgname}-${pkgver}"
    python -m pytest -vv
}

package() {
    cd "${_pipname}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENCE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
