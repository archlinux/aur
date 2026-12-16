# Maintainer: Robin Trioux <robin@trioux.eu>

pkgname=python-miniaudio
pkgver=1.73
pkgrel=1
pkgdesc="Python bindings for the miniaudio audio playback, recording, decoding and conversion library"
arch=('x86_64')
url="https://github.com/irmen/pyminiaudio"
license=('MIT')
depends=(
    'python'
    'python-cffi'
)
optdepends=(
    'python-numpy: numpy array support for sample buffers'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-setuptools'
)
source=("https://files.pythonhosted.org/packages/source/m/miniaudio/miniaudio-${pkgver}.tar.gz")
sha256sums=('6652da7e60fabde24d4f3b56c062d4be5f3bfb626818c5a2877f2c782d6e2c4f')

build() {
    cd "miniaudio-${pkgver}"

    python -m build --wheel --no-isolation
}

package() {
    cd "miniaudio-${pkgver}"

    python -m installer --destdir="$pkgdir" dist/*.whl

    install -Dm644 LICENSE \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

