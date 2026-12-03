# Contributor: Chris Oelmueller <chris.oelmueller@gmail.com>
# Contributor: devome <evinedeng@hotmail.com>
# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=mmh3
pkgname="python-${_pkgname}"
pkgver=5.3.2
pkgrel=1
pkgdesc="Python extension for MurmurHash (MurmurHash3), a set of fast and robust hash functions."
arch=("x86_64" "aarch64" "i686")
url="https://github.com/hajimes/${_pkgname}"
license=('MIT')
depends=("python")
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${_pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_pkgname::1}/${_pkgname}/${_pkgname}-${pkgver}.tar.gz")
b2sums=('f17a21031c7e207f0244dc35b2cfa7f702c67517c74515b266c8d5d609e3b824055327ca8e9dc044f4f1e6088e2a3cd259149452e15b232147543bed7bf6065e')

build() {
    cd "${_pkgname}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_pkgname}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
