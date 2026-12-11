# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=openinference-instrumentation-litellm
pkgname=python-$_name
pkgver=0.1.64
pkgrel=1
pkgdesc="OpenInference liteLLM Instrumentation."
arch=('any')
_repo="https://github.com/Arize-ai/openinference"
url="$_repo/tree/main/python/instrumentation/$_name"
license=('Apache-2.0')
depends=('python'
         'python-opentelemetry-api'
         'python-opentelemetry-sdk'
         'python-opentelemetry-instrumentation'
         'python-openinference-instrumentation'
         'python-openinference-semantic-conventions'
         'python-wrapt'
         'python-setuptools')
makedepends=('python-hatchling'
             'python-build'
             'python-installer')
checkdepends=('python-pytest-asyncio'
              'python-litellm'
              'python-fastapi'
              'python-orjson'
              'python-opentelemetry-sdk'
              'python-opentelemetry-instrumentation-httpx'
              'python-pytest-recording'
              'python-tenacity')
source=("$_name-$pkgver.tar.gz::$_repo/archive/refs/tags/$pkgname-v$pkgver.tar.gz"
        "fix-duplicated-thinking-text.patch"
        "litellm-1.113-tests.patch")
sha256sums=('86d73c19bd017e894fdcc561d7590e973b3089cd7d93cfbb22baf72604e4feeb'
            '40007b9e2e2557deae751e058df6d0a289aea0721eca29e64f97318beb635474'
            'd87ffcfdf04500dd930e0e528b49047638b2c7684239aa19da43dbf07471152f')

prepare() {
  cd "${_name%%-*}-$pkgname-v$pkgver/${pkgname/-//instrumentation/}"
  patch -Np1 -i "$srcdir"/fix-duplicated-thinking-text.patch
  # litellm 1.113 reads new attributes set in ResponsesAPIStreamingIterator.__init__, which the test's fake stream skips
  patch -Np1 -i "$srcdir"/litellm-1.113-tests.patch
}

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
