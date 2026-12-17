# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=speechify-api
pkgname=python-$_name
pkgver=5.0.0
pkgrel=1
pkgdesc='Official Speechify API SDK.'
arch=('any')
_repo='https://github.com/Speechify-AI/sdk-python'
url="$_repo"
license=('MIT')
depends=('python'
         'python-httpx'
         'python-pydantic'
         'python-pydantic-core'
         'python-typing_extensions')
makedepends=('python-poetry-core'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio')
optdepends=('python-aiohttp: aiohttp'
            'python-httpx-aiohttp: aiohttp')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('533abb12550daa98ea9021f13ab4c627644063a428f6b1b84ab6c8d862f87dad')

build() {
  cd "sdk-python-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "sdk-python-$pkgver"
  PYTHONPATH="$PWD"/src pytest "${pytest_options[@]}" tests
}

package() {
  cd "sdk-python-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
