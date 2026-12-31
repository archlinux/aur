# Maintainer: TheFeelTrain <the@feeltra.in>

_plugin=graph
pkgname=vsview-${_plugin}
pkgver=0.3.0
pkgrel=1
pkgdesc="Interactive dependency graph visualizer for vsview, built on vsgraph and Cytoscape.js"
arch=("x86_64")
url='https://github.com/Jaded-Encoding-Thaumaturgy/vs-view'
license=("EUPL-1.2")
depends=(
    "vsview>=0.18.0"
    "vapoursynth-plugin-graph>=1.0.2"
)
makedepends=(
    "git"
    "nodejs"
    "pnpm"
    "python-build"
    "python-installer"
    "python-wheel"
    "python-hatchling"
    "python-hatch-js"
    "python-versioningit"
)
source=("${pkgname}::git+${url}.git#tag=${_plugin}/v${pkgver}")
sha256sums=('SKIP')

build() {
    cd "${pkgname}/src/plugins/${_plugin}" || exit
    python -m build --wheel --no-isolation
}

package() {
    cd "${pkgname}/src/plugins/${_plugin}" || exit
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
