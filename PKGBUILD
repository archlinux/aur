# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=tuf
pkgname=python-$_name
pkgver=7.0.1
pkgrel=1
pkgdesc='A secure updater framework for Python.'
arch=('any')
url="https://github.com/theupdateframework/python-$_name"
license=('Apache-2.0 OR MIT')
depends=('python'
         'python-securesystemslib'
         'python-urllib3')
makedepends=('python-hatchling'
             'python-build'
             'python-installer')
checkdepends=('python-cryptography'
              'python-freezegun')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3698590165fda750b1f23495847b3ef879685bb3c02055ebe34165a0c94f0d99')

prepare() {
  cd "python-$_name-$pkgver"
  # Use the hatchling version shipped by Arch
  sed -i '/^requires = /s/"hatchling *[<>=!~][^"]*"/"hatchling"/' pyproject.toml
}

build() {
  cd "python-$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "python-$_name-$pkgver"
  python -m unittest -v
}

package() {
  cd "python-$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE-MIT -t "$pkgdir"/usr/share/licenses/$pkgname/
}
