# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=llama-api-client
pkgname=python-$_name
pkgver=0.6.0
pkgrel=1
pkgdesc='The official Python library for the llama-api-client API.'
arch=('any')
url='https://github.com/meta-llama/llama-api-python'
license=('MIT')
depends=('python'
         'python-httpx'
         'python-pydantic'
         'python-typing_extensions'
         'python-anyio'
         'python-distro'
         'python-sniffio')
makedepends=('python-hatchling'
             'python-hatch-fancy-pypi-readme'
             'python-build'
             'python-installer')
checkdepends=('python-respx'
              'python-pytest'
              'python-pytest-asyncio'
              'python-dirty-equals'
              'python-pytest-xdist'
              'python-aiohttp'
              'python-httpx-aiohttp')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('90647dd9306acdd6daa2b9b8488a76965e7e6d8f21502f8af1ff1984dc5b874e')

prepare() {
  cd "llama-api-python-$pkgver"
  # Use the hatchling version shipped by Arch
  sed -i '/^requires = /s/"hatchling[<>=!~][^"]*"/"hatchling"/' pyproject.toml
}

build() {
  cd "llama-api-python-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  export DEFER_PYDANTIC_BUILD=false
  local pytest_options=(
    -vv
    --disable-warnings
    -p 'no:benchmark'
  )
  cd "llama-api-python-$pkgver"
  PYTHONPATH="$PWD"/src pytest "${pytest_options[@]}" tests
}

package() {
  cd "llama-api-python-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
