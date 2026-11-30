# Maintainer: Andreas Wendleder <gonsolo@gmail.com>
pkgname=python-ciel
pkgver=3.3.0
pkgrel=1
pkgdesc="A tool for managing Process Design Kits (PDKs) for ASIC and FPGA flows."
arch=('any')
url="https://github.com/fossi-foundation/ciel"
license=('Apache-2.0')

depends=(
    'git'
    'python'
    'python-click'
    'python-httpx2'
    'python-pcpp'
    'python-pyyaml'
    'python-rich'
    'python-truststore'
    'python-zstandard'
)

makedepends=(
    'python-build'
    'python-installer'
    'python-poetry-core'
    'python-setuptools'
    'python-wheel'
)

source=("ciel-${pkgver}.tar.gz::https://github.com/fossi-foundation/ciel/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('3b660ca36175f8ee42359d2d0a69b0aefc842d34672f1ea643c99c92d772ce4e')

build() {
    cd "ciel-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "ciel-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
    find "$pkgdir" -type d -name "__pycache__" -exec rm -rf {} +
}
