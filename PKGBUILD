# Maintainer: TheFeelTrain <the@feeltra.in>

pkgname=python-vsstubs
_origpkgname=vsstubs
pkgver=3.0.2
pkgrel=1
pkgdesc='Typing stubs for VapourSynth'
arch=('any')
url='https://github.com/Ichunjo/vs-stubs'
license=('MIT')
depends=(
    'python'
    'vapoursynth'
    'python-cyclopts'
    'python-rich'
    'python-typing_extensions'
    'python-build'
    'python-uv-build'
    'python-packaging'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-hatchling'
    'python-versioningit'
)
source=('https://files.pythonhosted.org/packages/49/a4/110221b297eb755e3ff4ae72140eb4cca10ed006108258b011bae3c359e8/vsstubs-3.0.2.tar.gz')
sha256sums=('9a2c40c076c9679bac715a643687b0bcd7c410cbb8522254904bbc77e94c5070')

build() {
    cd "${_origpkgname}-${pkgver}" || exit
    python -m build --wheel --no-isolation
}

package() {
    cd "${_origpkgname}-${pkgver}" || exit
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
