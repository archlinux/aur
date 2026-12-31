# Maintainer: TheFeelTrain <the@feeltra.in>

pkgname=python-vsremote
_origpkgname=vsremote
pkgver=0.7.0
pkgrel=1
pkgdesc='Remote execution and frame proxy for VapourSynth'
arch=('x86_64')
url='https://github.com/Ichunjo/vs-remote'
license=('MIT')
depends=(
    'python'
    'vapoursynth>=79'
    'python-vsjetengine>=2.0.0'
    'python-pyzmq>=27.1.0'
    'python-msgspec>=0.21.1'
    'python-cyclopts>=5.2.0'
    'python-rich>=15.0.0'
    'python-psutil>=7.0.0'
    # backports-zstd is only required for Python <= 3.13.
)
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-hatchling'
    'python-hatch-rs'
    'python-uv-dynamic-versioning'
    'rust'
)
source=('https://files.pythonhosted.org/packages/e8/c6/47730001f37c457b50f62ddd6c03072d8def3a342f902317e2a129563c4a/vsremote-0.7.0.tar.gz')
sha256sums=('260087f14dc86bea13fe211c47657a419987552acc61df42524f5ef00360cc7c')

build() {
    cd "${_origpkgname}-${pkgver}" || exit
    python -m build --wheel --no-isolation
}

package() {
    cd "${_origpkgname}-${pkgver}" || exit
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
