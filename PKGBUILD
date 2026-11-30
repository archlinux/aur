# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor="anlar"
pkgname="tewi"
pkgver=5.0.0
pkgrel=1
pkgdesc="Text-based interface for BitTorrent clients (Transmission, qBittorrent, Deluge, rTorrent)"

_pypi_package=${pkgname}-torrent
_pypi_version=${pkgver}

license=('GPL-3.0-or-later')
arch=('any')

_url_pypi="https://pypi.org/project/${pkgname}/"
_url_github="https://github.com/${pkgauthor}/${pkgname}"
url=${_url_github}

provides=("${pkgname}")
makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer')
depends=('python' 'python-pyperclip' 'python-rich' 'python-textual' 'python-platformdirs' 'python-requests' 'python-qbittorrent-api' 'python-transmission-rpc' 'python-shtab')
optdepends=('python-debugpy: remote debugging with --debug')

source=("https://files.pythonhosted.org/packages/source/${_pypi_package::1}/${_pypi_package//-/_}/${_pypi_package//-/_}-${_pypi_version}.tar.gz")
# source=("${_pypi_package}-${_pypi_version}.tar.gz::${_url_github}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a31c8ec8335873547b186ce1624688b31007edb6835bfa56f36e3482772cb0ef')

build() {
    cd "${srcdir}/${_pypi_package//-/_}-${pkgver}/" || exit

    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_pypi_package//-/_}-${pkgver}/" || exit

    python -m installer --destdir="${pkgdir}" dist/*.whl

    # install -Dm644 "completions/bash/${pkgname}" "${pkgdir}/usr/share/bash-completion/completions/${pkgname}"

    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 "LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
