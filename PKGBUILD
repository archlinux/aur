# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=python-camoufox
_name=camoufox
pkgver=0.5.11
pkgrel=1
pkgdesc="Wraps around Playwright's API to help automatically generate & inject unique device characteristics (OS, CPU info, navigator, fonts, headers, screen dimensions, viewport size, WebGL, addons, etc.) into Camoufox."
arch=(any)
url="https://pypi.org/project/camoufox/"
license=(MIT)
depends=(python)
makedepends=(python-build python-installer python-wheel python-poetry)
source=("https://pypi.org/packages/source/${_name:0:1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('e041e9fd9528a03523ed1a51f63920e9abed0ab3e9241b734567d98de9e93449')

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
}
