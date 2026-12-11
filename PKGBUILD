# Maintainer: devome <evinedeng@hotmail.com>

_pkgname=transmission-rpc
pkgname="python-${_pkgname}"
pkgver=7.0.13
pkgrel=1
pkgdesc="Python module that implements the Transmission bittorent client JSON-RPC protocol"
arch=('any')
url="https://github.com/trim21/${_pkgname}"
license=('MIT')
depends=(python-requests python-typing_extensions)
makedepends=(python-build python-installer python-setuptools)
checkdepends=(python-coverage python-pytest python-yarl)
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d29694bec8e6e1178da3d8eb9617673aea0ed1921a7f7e17623106072e7e0176')

build() {
    cd "${_pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}

check() {
    cd "${_pkgname}-${pkgver}"
    pytest -v -k "not (test_real or test_groups)"
}

package() {
    cd "${_pkgname}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
