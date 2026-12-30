# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_execname=nless
pkgauthor=mpryor
pkgname=nothing-less
pkgver=2.4.0
pkgrel=1
pkgdesc="A TUI paging application with enhanced support for tabular data and real-time streaming"

_pypi_package=${pkgname}
_pypi_version=${pkgver}

license=('MIT')
arch=('any')

_url_pypi="https://pypi.org/project/${_pypi_package}/"
_url_github="https://github.com/${pkgauthor}/${pkgname}"
url="${_url_github}"

provides=("${_execname}")
makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer' 'python-poetry' 'python-hatchling')
depends=('python' 'python-textual' 'python-packaging' 'python-rich' 'python-pyperclip')

# source=("https://files.pythonhosted.org/packages/source/${_pypi_package::1}/${_pypi_package//-/_}/${_pypi_package//-/_}-${_pypi_version}.tar.gz")
source=("${pkgname}-${pkgver}.tar.gz::${_url_github}/archive/${pkgver}.tar.gz")
sha256sums=('39877d5838d3d0fb61cbc7c369fb4455dbc0a164bc899d11270ea32c2fe52f90')

build() {
    cd "${srcdir}/${_execname}-${pkgver}/" || exit

    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_execname}-${pkgver}/" || exit

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
