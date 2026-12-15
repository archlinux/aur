# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor="tox-dev"
_appname="python-sbom"

pkgname=${_appname}
pkgver=0.6.0
pkgrel=1
pkgdesc="SBOMs for Python distributions: write PEP 770 CycloneDX SBOMs into wheels"

_pypi_package=${pkgname}
_pypi_version=${pkgver}

license=('MIT')
arch=('any')

_url_pypi="https://pypi.org/project/${_pypi_package}/"
_url_github="https://github.com/${_appauthor}/${_appname}"
url="${_url_github}"

makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer' 'python-uv-build' 'python-hatchling' 'python-hatch-fancy-pypi-readme' 'python-hatch-vcs' 'python-zipremove')
depends=('python' 'python-packaging' 'python-packageurl-python' 'python-setuptools' 'python-installer' 'python-pdm' 'python-pdm-backend' 'python-hatchling' 'python-zipremove' 'python-license-expression')

source=("https://files.pythonhosted.org/packages/source/${_pypi_package::1}/${_pypi_package//-/_}/${_pypi_package//-/_}-${_pypi_version}.tar.gz")
# source=("${_pypi_package}-${_pypi_version}.tar.gz::${_url_github}/archive/refs/tags/v${_pypi_version}.tar.gz")
sha256sums=('421c17401046b3eeafb5b46cdac1ff3b5d56664ea63fb2b0155977fe11c54898')


build() {
    cd "${srcdir}/${_pypi_package//-/_}-${_pypi_version}/"

    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_pypi_package//-/_}-${_pypi_version}/"

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
