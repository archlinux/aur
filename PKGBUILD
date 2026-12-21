# Maintainer: devome <evinedeng@hotmail.com>

_pipname=httpx2_kerberos
_pkgname=${_pipname//_/-}
pkgname="python-${_pkgname}"
pkgver=2.1.1
pkgrel=1
pkgdesc="Kerberos authentication for HTTPX2"
arch=('any')
url="https://github.com/achapkowski/${_pipname}"
license=('MIT')
depends=('python' 'python-cryptography' 'python-httpx2' 'python-pyspnego')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("${_pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_pipname::1}/${_pipname}/${_pipname}-${pkgver}.tar.gz")
sha256sums=('6ed09d0eec5e8331f58275b306ac93d3f5f950111caf6e3fe37ba52b7fb59371')

build() {
    cd "${_pipname}-${pkgver}"
    python -m build --wheel --no-isolation
}

check() {
    cd "${_pipname}-${pkgver}"
    python -m pytest -vv
}

package() {
    cd "${_pipname}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
