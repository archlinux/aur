# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=charcut
pkgname=python-$_name
pkgver=1.1.1
pkgrel=1
pkgdesc='Character-based MT evaluation and difference highlighting'
arch=('any')
url="https://github.com/BramVanroy/CharCut"
license=('GPL-3.0-only')
depends=('python')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
checkdepends=('python-pytest')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3a24d5a1c7a75da1123877bba90c4be895510bf1552300f16e3adcb3d7806b84')

build() {
  cd "CharCut-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "CharCut-$pkgver"
  PYTHONPATH=src python -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "CharCut-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
