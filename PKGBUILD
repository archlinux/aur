# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=python-browserforge
_name=${pkgname#python-}
pkgver=2.0.1
pkgrel=1
pkgdesc="Browser header and fingerprint generator that mimics the frequency of different browsers, operating systems, and devices found in the wild.."
arch=(any)
url="https://pypi.org/project/browserforge/"
license=(Apache-2.0)
depends=(python)
makedepends=(
  'python-build'
  'python-installer'
  'python-wheel'
  'python-hatchling'
)
source=("https://pypi.org/packages/source/${_name:0:1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('a002eb31f47a20f897123917fe5147a6955264f43f1c59fac6ae26ef0c3dc3b4')

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
}
