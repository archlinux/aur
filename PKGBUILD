# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=pytest-asyncio-concurrent
pkgname=python-$_name
pkgver=0.5.2
pkgrel=2
pkgdesc='Pytest plugin to execute python async tests concurrently.'
arch=('any')
url='https://github.com/czl9707/pytest-asyncio-concurrent'
license=('MIT')
depends=('python' 'python-pytest')
makedepends=('python-setuptools' 'python-build' 'python-installer' 'python-wheel')
checkdepends=('python-pytest' 'python-pytest-asyncio')
source=("$url/archive/refs/tags/$pkgver.tar.gz"
        "python314-event-loop.patch"
        "pytest91-setupstate.patch")
sha256sums=('63ee2f8313e3cb6e7421221a6acc06b33fe2f597c192ca2d49fb586f36ab9278'
            'dc481f6b4da3aad4a07317846e08beb3263f600f17f38d94d762d30b16f9d15a'
            'e414da5dd9105ecd3ade353a39ebc942e2dfc12b61202dcc1dc72e029cae7cb7')

prepare() {
  cd "$srcdir/$_name-$pkgver"
  patch -Np1 -i ../python314-event-loop.patch
  patch -Np1 -i ../pytest91-setupstate.patch
}

build() {
  cd "$srcdir"/$_name-$pkgver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$srcdir"/$_name-$pkgver
  PYTHONPATH=$PWD pytest "${pytest_options[@]}" tests
}

package() {
  cd "$srcdir"/$_name-$pkgver
  python -m installer --destdir="$pkgdir" dist/*.whl
}
