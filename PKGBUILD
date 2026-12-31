# Maintainer: TheFeelTrain <the@feeltra.in>

_plugin=remote
pkgname=vsview-${_plugin}
pkgver=0.5.0
pkgrel=1
pkgdesc='A VSView plugin that provides remote execution for VapourSynth, leveraging the vsremote library.'
arch=('x86_64')
url='https://github.com/Jaded-Encoding-Thaumaturgy/vs-view'
license=('MIT')
depends=(
    'vsview>=0.11.0'
    'python-keyring>=25.7.0'
    'python-vsremote>=0.6.0'
)
makedepends=(
    'git'
    'nodejs'
    'pnpm'
    'python-build'
    'python-installer'
    'python-wheel'
    'python-hatchling'
    'python-hatch-js'
    'python-versioningit'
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
