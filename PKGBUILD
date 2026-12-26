# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=fasta2a
pkgname=python-$_name
pkgver=2.1.3
pkgrel=1
pkgdesc="Convert an AI Agent into a A2A server! ✨"
arch=('any')
url="https://github.com/datalayer/fasta2a"
license=('MIT')
depends=('python'
         'python-starlette'
         'python-pydantic'
         'python-opentelemetry-api')
makedepends=('python-hatchling'
             'python-uv-dynamic-versioning'
             'python-build'
             'python-installer')
checkdepends=('python-anyio'
              'python-asgi-lifespan'
              'python-dirty-equals'
              'python-httpx'
              'python-inline-snapshot'
              'python-pytest')
optdepends=('python-logfire: logfire'

            'python-pydantic-ai-slim: pydantic-ai')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ca293abdfd980dd3e146160708ce9de71087026d10e2e9a7c9995c86acad6128')

prepare() {
  cd "$_name-$pkgver"
  # Use the uv-dynamic-versioning version shipped by Arch
  sed -i '/^requires = /s/"uv-dynamic-versioning[<>=!~][^"]*"/"uv-dynamic-versioning"/' pyproject.toml
}

build() {
  cd "$_name-$pkgver"
  export UV_DYNAMIC_VERSIONING_BYPASS=$pkgver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
  )
  cd "$_name-$pkgver"
  PYTHONPATH=$PWD pytest "${pytest_options[@]}" tests
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir"/usr/share/licenses/$pkgname/
}
