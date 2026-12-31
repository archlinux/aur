# Maintainer: TheFeelTrain <the@feeltra.in>

pkgname=vapoursynth-plugin-graph
_origpkgname=vapoursynth_graph
pkgver=1.1.0
pkgrel=1
pkgdesc='VapourSynth filter graph inspection'
arch=('x86_64')
url='https://github.com/Ichunjo/vs-graph'
license=('EUPL-1.2')
depends=(
    'python'
    'vapoursynth>=79'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'rust'
    'python-hatchling'
    'python-hatch-rs'
    'python-packaging'
    'python-uv-dynamic-versioning'
)
provides=(
    'vapoursynth-graph'
)
source=('https://files.pythonhosted.org/packages/c5/29/12fd7c486e2cfc3650866c59ab51a7cea84f1138678478f41ec4aefc6f74/vapoursynth_graph-1.1.0.tar.gz')
sha256sums=('79449c800067f875952906ef4d64db873e34cd9fbe8d2ea08d11ccb2d233da96')

build() {
    cd "${_origpkgname}-${pkgver}" || exit
    # Upstream pins exact build-tool versions; use Arch's packaged versions.
    sed -i -E 's/(hatchling|hatch-rs|packaging|uv-dynamic-versioning)==[^"]*/\1/g' pyproject.toml
    GRAPH_MULTIPLE_TARGET=1 python -m build --wheel --no-isolation
}

package() {
    cd "${_origpkgname}-${pkgver}" || exit
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
