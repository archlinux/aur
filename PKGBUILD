# $Id$
# Maintainer: Shane Stone <shanewstone gmail>
_pkgname=cmcrameri
pkgname=python-"${_pkgname}"
pkgver=1.10
pkgrel=1
pkgdesc="A wrapper around Fabio Crameris perceptually uniform colourmaps for geosciences."
arch=('any')
url="https://github.com/callumrollo/${_pkgname}/"
license=('MIT')
makedepends=('python-setuptools' 'python-setuptools-scm' 'python-build' 'python-wheel' 'python-installer')
depends=('python-numpy' 'python-matplotlib' 'python-packaging')
source=("${pkgname}-${pkgver}::https://github.com/callumrollo/cmcrameri/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('e8077ffc59aed96f0fcbd684dd9b624ce724a165e3537992672fa5db0ee274b6ded7df0a60ab2fedc7cf9d82924e8a72f005a406863c0199c19dcd981fdae113')

build() {

    cd "${_pkgname}-${pkgver}"

    SETUPTOOLS_SCM_PRETEND_VERSION="${pkgver}" python -m build --wheel --no-isolation

}

package() {

    cd "${_pkgname}-${pkgver}"

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

}
