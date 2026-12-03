# $Id$
# Maintainer: Shane Stone <shanewstone gmail>
_pkgname=cmcrameri
pkgname=python-"${_pkgname}"
pkgver=2.0.2
pkgrel=1
pkgdesc="A wrapper around Fabio Crameris perceptually uniform colourmaps for geosciences."
arch=('any')
url="https://github.com/callumrollo/${_pkgname}/"
license=('MIT')
makedepends=('python-setuptools' 'python-setuptools-scm' 'python-build' 'python-wheel' 'python-installer')
depends=('python-numpy' 'python-matplotlib' 'python-packaging')
source=("${pkgname}-${pkgver}::https://github.com/callumrollo/cmcrameri/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('fbfc70de6266c9629686e85afa9048343d20dcf5fafde05037083b2e483068105d4bc58a37f953312ecf0c89c8a9ef1c10237faee443b0aa7b8954220f79cd7f')

build() {

    cd "${_pkgname}-${pkgver}"

    SETUPTOOLS_SCM_PRETEND_VERSION="${pkgver}" python -m build --wheel --no-isolation

}

package() {

    cd "${_pkgname}-${pkgver}"

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

}
