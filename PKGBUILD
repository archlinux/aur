# Maintainer: TheFeelTrain <the@feeltra.in>

_plugin=comp
pkgname=vsview-${_plugin}
pkgver=0.18.1
pkgrel=1
pkgdesc="A vsview plugin to make comparison backed by Slowpoke Pics"
arch=("x86_64")
url='https://github.com/Jaded-Encoding-Thaumaturgy/vs-view'
license=("MIT")
depends=(
    "vsview"
    "python-niquests"
    "python-pathvalidate"
    "python-jinja"
    "python-anyio"
    "python-keyring"
)
makedepends=(
    "git"
    "python-build"
    "python-installer"
    "python-wheel"
    "python-setuptools"
    "python-hatchling"
    "python-versioningit"
    "python-hatch-sbom"
)
source=("${pkgname}::git+${url}.git#tag=${_plugin}/v${pkgver}")
sha256sums=('9e5643ce9f849d18b8a0b10d6c45f7ec7e42f19e7384629951a117d391f2d1a1')

package() {
    cd "${pkgname}/src/plugins/${_plugin}" || exit
    python -m build --wheel --no-isolation
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
