# Maintainer: J. Nathanael Philipp (jnphilipp) <nathanael@philipp.land>

pkgname=python-weasel
_pkg="${pkgname#python-}"
pkgver=1.1.0
pkgrel=2
pkgdesc="A small and easy workflow system"
url="https://github.com/explosion/weasel/"
depends=(
    "python-click"
    "python-confection"
    "python-wasabi"
    "python-srsly"
    "python-typer"
    "python-cloudpathlib"
    "python-smart_open"
    "python-httpx2"
    "python-pydantic"
)
makedepends=(
	"python-build"
	"python-installer"
	"python-setuptools"
	"python-wheel"
    "python-pytest"
    "git"
)
license=("MIT")
arch=(any)
source=("${pkgname}-${pkgver}-${pkgrel}.tar.gz::${url}/releases/download/release-v${pkgver}/${_pkg}-${pkgver}.tar.gz")
sha256sums=("9d7a05e976956a2506e9b0c7615187b0591f7922153070a98e8bb25272892639")

build() {
    cd ${_pkg}-${pkgver}
    python -m build --wheel --no-isolation
}

check() {
    cd ${_pkg}-${pkgver}
    python -m pytest
}

package() {
    cd ${_pkg}-${pkgver}
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
