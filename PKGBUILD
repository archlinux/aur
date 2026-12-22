# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor="jzr-supove"
pkgname="jzr-tools"
pkgver=0.7.0
pkgrel=1
pkgdesc="Everyday file and machine jobs from one command, all on your machine"

_pypi_package=${pkgname}
_pypi_version=${pkgver}

license=('MIT')
arch=('any')

_url_pypi="https://pypi.org/project/${pkgname}/"
_url_github="https://github.com/${pkgauthor}/${pkgname}"
url='https://jzr.uz/tools'

provides=("${_pypi_package%-tools}")
makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer' 'python-hatchling')
depends=('python' 'python-psutil' 'python-click' 'python-questionary' 'python-prompt_toolkit' 'python-pypdfium2' 'python-pillow-heif' 'python-openpyxl' 'python-mcp' 'python-yaml' 'python-tomli-w' 'python-mutagen' 'python-pillow' 'python-anyio' 'python-pypdf')

# source=("https://files.pythonhosted.org/packages/source/${_pypi_package::1}/${_pypi_package//-/_}/${_pypi_package//-/_}-${_pypi_version}.tar.gz")
source=("${_pypi_package}-${_pypi_version}.tar.gz::${_url_github}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c430434fca2a9c6d22a18c564aeabfaf0b3f83c3454dce23964eca505fa9bd37')

build() {
    cd "${srcdir}/${_pypi_package}-${_pypi_version}/" || exit

    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_pypi_package}-${_pypi_version}/" || exit

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
