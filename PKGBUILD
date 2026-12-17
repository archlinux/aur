# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=rimelabs-sdk
pkgname=python-$_name
pkgver=0.1.0a35
pkgrel=1
pkgdesc='Async Rime speech SDK.'
arch=('any')
_repo='https://github.com/rimelabs/rime-sdk'
url="$_repo/tree/main/python"
license=('MIT AND Apache-2.0')
depends=('python'
         'python-grpcio'
         'python-rime-api'
         'python-httpx'
         'python-websockets'
         'python-audioop-lts')
makedepends=('python-hatchling'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-jsonschema'
              'python-pyyaml')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/python-v${pkgver/a/-alpha.}.tar.gz")
sha256sums=('4fe20ac26e1cc7b33edb308cc65fdd913ad884fc26560778dd2d16b52b630ce0')

build() {
  cd "rime-sdk-python-v${pkgver/a/-alpha.}/python"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "rime-sdk-python-v${pkgver/a/-alpha.}/python"
  PYTHONPATH="$PWD/src" python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "rime-sdk-python-v${pkgver/a/-alpha.}/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
