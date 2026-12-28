# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=cer
pkgname=python-$_name
pkgver=1.2.0
pkgrel=1
pkgdesc='Translation Edit Rate on the character level'
arch=('any')
url="https://github.com/BramVanroy/CharacTER"
license=('GPL-3.0-only')
depends=('python'
         'python-levenshtein')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
checkdepends=('python-pytest')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4c5b3919fd15739394be6f310b7bbf46854ff9bd81a047c57852058ea3be88ae')

build() {
  cd "CharacTER-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "CharacTER-$pkgver"
  PYTHONPATH=src python -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "CharacTER-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
