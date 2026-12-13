# Maintainer: Korialo <korialo001[at]gmail[dot]com>
# Contributer: John Gerritse <tyrannis dot hawk at gmail dot com>
# Contributer: Michał Wojdyła < micwoj9292 at gmail dot com >

pkgname=python-pysubs2
_name=${pkgname#python-}
pkgver=1.9.1
pkgrel=1
pkgdesc="A Python library for editing subtitle files"
arch=('any')
url="https://pysubs2.readthedocs.io"
license=('MIT')
depends=('python>=3.12')
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-hatchling'
    #'python-sphinx'           # Doc dependencies:
    #'python-sphinx_rtd_theme' # TODO.
    #'python-enum-tools'
)
checkdepends=('python-pytest' 'python-pytest-timeout')
source=("https://github.com/tkarabela/pysubs2/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('0f6c3229a67b9fff45434a05ec0970c06dedbcce7035a4e300d2038b80453b5b')

build() {
    cd "${_name}-${pkgver}"

    python -m build --wheel --no-isolation
}

check() {
    cd "${_name}-${pkgver}"

    export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
    export PYTEST_PLUGINS="pytest_timeout"
    pytest
}

package() {
    cd "${_name}-${pkgver}"

    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
