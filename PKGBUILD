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
source=(
    "${pkgname}::git+${url}.git#tag=${_plugin}/v${pkgver}"
    "ruff-fallback.patch"
)
sha256sums=('e85a159771f54e10d919655682499890a703ae42afa7029ab00bec9bd0ea1d32'
            '0c93de6cb0047985f59d2e1cf04a65f1d762c968f0b35bec571bce63d37a4ad2')

prepare() {
    cd "${pkgname}" || exit
    patch -Np1 -i "${srcdir}/ruff-fallback.patch"
}

build() {
    cd "${pkgname}/src/workspaces/${_plugin}" || exit
    python -m build --wheel --no-isolation
}

package() {
    cd "${pkgname}/src/workspaces/${_plugin}" || exit
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
