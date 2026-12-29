# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=python-browserforge
_name=${pkgname#python-}
pkgver=2.1.1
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
sha256sums=('e79e3c0a8fa14a934944dc0f815cf880411761a325f0b73e42de35cf59425f2b')

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
}
