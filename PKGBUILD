# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Jacob S. Gordon <jacob.as.gordon@gmail.com>
# Contributor: jyantis <yantis@yantis.net>
# shellcheck disable=SC2034,SC2154,SC2164

_pkgbase=nameparser
pkgname=python-${_pkgbase}
pkgver=3.2.2
pkgrel=1
pkgdesc="A simple Python module for parsing human names into their individual components"
arch=(any)
url="https://github.com/derek73/${pkgname}"
license=(LGPL-2.1-or-later)
depends=(python)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-pytest-xdist python-pytest-timeout python-hypothesis)

_pkgdir="${pkgname}-${pkgver}"
source=("${_pkgdir}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha512sums=('1792ef86b1404e7c9900a9ebd743a1040f57a4656d67f698891591ea3b8ccf75f1022b4f50e30557a2aa6be08f877c4a6cac26568fdb96c14b1f337a0c7db81b')

build() {
    cd "${srcdir}/${_pkgdir}"
    export PYTHONHASHSEED=0
    python -m build --wheel --no-isolation
}

check() {
    cd "${srcdir}/${_pkgdir}"
    pytest
}

package() {
    cd ${pkgname}-${pkgver}
    PYTHONPYCACHEPREFIX="${PWD}/.cache/cpython/" \
                       python -m installer \
                       --prefix=/usr --destdir="${pkgdir}" dist/*.whl
    install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm 644 README.rst "${pkgdir}/usr/share/doc/${pkgname}"
}

