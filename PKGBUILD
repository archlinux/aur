# Maintainer: TheFeelTrain <the@feeltra.in>

_plugin=remote
pkgname=vsview-${_plugin}
pkgver=0.5.0
pkgrel=2
pkgdesc='A VSView plugin that provides remote execution for VapourSynth, leveraging the vsremote library.'
arch=('x86_64')
url='https://github.com/Jaded-Encoding-Thaumaturgy/vs-view'
license=('MIT')
depends=(
    'vsview'
    'python-keyring'
    'python-vsremote'
)
makedepends=(
    'git'
    'python-build'
    'python-installer'
    'python-wheel'
    'python-hatchling'
    'python-versioningit'
)
source=("${pkgname}::git+${url}.git#tag=${_plugin}/v${pkgver}")
sha256sums=('8fa9e7cf836adce042bec007b954e5769569ad2c09b658fe27c0858cabae1f3b')

build() {
    cd "${pkgname}/src/workspaces/${_plugin}" || exit
    python -m build --wheel --no-isolation
}

package() {
    cd "${pkgname}/src/workspaces/${_plugin}" || exit
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
