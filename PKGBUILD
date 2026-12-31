# Maintainer: TheFeelTrain <the@feeltra.in>

_plugin=editor
pkgname=vsview-${_plugin}
pkgver=0.6.0
pkgrel=1
pkgdesc='Monaco-based code editor workspace for VSView'
arch=('x86_64')
url='https://github.com/Jaded-Encoding-Thaumaturgy/vs-view'
license=('EUPL-1.2')
depends=(
    'vsview>=0.15.0'
    'python-platformdirs>=4.11.0'
    'pyrefly>=1.4.1'
    'ruff>=0.16.0'
    'python-vsstubs>=2.2.0'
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
