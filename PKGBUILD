# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=openinference-instrumentation-dspy
pkgname=python-$_name
pkgver=0.1.62
pkgrel=1
pkgdesc="OpenInference DSPy Instrumentation."
arch=('any')
_repo="https://github.com/Arize-ai/openinference"
url="$_repo/tree/main/python/instrumentation/$_name"
license=('Apache-2.0')
depends=('python'
         'python-opentelemetry-api'
         'python-opentelemetry-instrumentation'
         'python-opentelemetry-semantic-conventions'
         'python-openinference-instrumentation'
         'python-openinference-semantic-conventions'
         'python-wrapt'
         'python-typing_extensions')
makedepends=('python-hatchling'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-dspy'
              'python-opentelemetry-sdk'
              'python-pytest-recording'
              'python-litellm'
              'python-urllib3'
              'python-vcrpy')
optdepends=('python-dspy: instruments')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/$pkgname-v$pkgver.tar.gz")
sha256sums=('7cdcd34188a3f7b37d20113dbf87520006d9e44a02c58f5417cbce1fab674452')

build() {
  cd "${_name%%-*}-$pkgname-v$pkgver/${pkgname/-//instrumentation/}"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "${_name%%-*}-$pkgname-v$pkgver/${pkgname/-//instrumentation/}"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" tests
}

package() {
  cd "${_name%%-*}-$pkgname-v$pkgver/${pkgname/-//instrumentation/}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
