# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=exa-py
pkgname=python-$_name
pkgver=2.31.0
pkgrel=1
pkgdesc="Python SDK for Exa API."
arch=('any')
url="https://github.com/exa-labs/exa-py"
license=('MIT')
depends=('python'
         'python-requests'
         'python-typing_extensions'
         'python-openai'
         'python-pydantic'
         'python-httpx'
         'python-httpcore'
         'python-dotenv')
makedepends=('python-poetry-core'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-pytest-mock')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('23c5f0f7e6ea5a665598b5810596f95cf8270fa09c5db63427cf5b94e03613fa')

prepare() {
  cd "$_name-$pkgver"
  # Python 3.14 moved warnings.deprecated's wrapper into _py_warnings
  sed -i 's/frozenset({"warnings", "typing_extensions"})/frozenset({"warnings", "_py_warnings", "typing_extensions"})/' exa_py/api_warnings.py
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --override-ini="addopts="
    --asyncio-mode=auto
    --fake-api
  )
  cd "$_name-$pkgver"
  PYTHONPATH=$PWD pytest "${pytest_options[@]}" tests/unit tests/integration
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
