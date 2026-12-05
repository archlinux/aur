# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=fal-client
pkgname=python-$_name
pkgver=1.1.0
pkgrel=1
pkgdesc='Python client for fal.ai.'
arch=('any')
_repo='https://github.com/fal-ai/fal'
url="$_repo/tree/main/projects/${_name//-/_}"
license=('Apache-2.0')
depends=('python'
         'python-aiofiles'
         'python-asyncstdlib'
         'python-certifi'
         'python-httpx'
         'python-httpx-sse'
         'python-msgpack'
         'python-websockets')
makedepends=('python-setuptools'
             'python-wheel'
             'python-setuptools-scm'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-pytest-mock'
              'python-pillow')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/${_name//-/_}_v$pkgver.tar.gz")
sha256sums=('8f43d0263bfa94039373286dabb2e7bb347a6b62d2b1bd65821fd93bc2174c97')

prepare() {
  cd "fal-${_name//-/_}_v$pkgver/projects/${_name//-/_}"
  # Use the setuptools-scm version shipped by Arch
  sed -i '/^requires = /s/"setuptools_scm\[toml\][<>=!~][^"]*"/"setuptools_scm[toml]"/' pyproject.toml
}

build() {
  cd "fal-${_name//-/_}_v$pkgver/projects/${_name//-/_}"
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "fal-${_name//-/_}_v$pkgver/projects/${_name//-/_}"
  PYTHONPATH=$PWD/src pytest "${pytest_options[@]}" tests
}

package() {
  cd "fal-${_name//-/_}_v$pkgver/projects/${_name//-/_}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
