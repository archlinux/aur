# Maintainer: Deon Spengler <deon@spengler.co.za>

pkgname=python-aubio-ledfx
pkgver=1.0.0
pkgrel=1
pkgdesc="Library to listen to audio signals and attempts to detect events"
arch=('x86_64')
url="https://github.com/LedFx/aubio-ledfx"
license=('GPL-3.0-only')
depends=('python' 'python-numpy')
makedepends=('python-build' 'python-installer' 'python-wheel' 'meson-python')
options=('!debug')
source=("https://github.com/LedFx/aubio-ledfx/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6ca12a7bf11d6f1e68005e950c0276b734a86ab5c6a7474d38b18856f2fface1')

build() {
    cd "aubio-ledfx-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "aubio-ledfx-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
