# Maintainer: enihcam <enihcam@noreply.gitcode.com>
# Contributor: Google LLC <googleapis-packages@google.com>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=a2a-sdk
pkgname=python-$_name
pkgver=1.4.0
pkgrel=1
pkgdesc='A2A Python SDK.'
arch=('any')
url='https://github.com/a2aproject/a2a-python'
license=('Apache-2.0')
depends=('python'
         'python-httpx'
         'python-pydantic'
         'python-protobuf'
         'python-google-api-core'
         'python-json-rpc'
         'python-googleapis-common-protos'
         'python-packaging')
makedepends=('python-hatchling'
             'python-uv-dynamic-versioning'
             'python-build'
             'python-installer')
checkdepends=('python-fastapi'
              'python-pyjwt'
              'python-pytest'
              'python-pytest-asyncio'
              'python-pytest-mock'
              'python-pytest-xdist'
              'python-respx'
              'python-rfc8785'
              'uvicorn'
              'python-pytest-timeout'
              'python-sse-starlette'
              'python-starlette'
              'python-cryptography'
              'python-grpcio'
              'python-opentelemetry-api'
              'python-opentelemetry-sdk'
              'python-sqlalchemy'
              'python-greenlet'
              'python-aiosqlite'
              'python-alembic')
optdepends=('python-sse-starlette: http-server'
            'python-starlette: http-server'

            'python-sse-starlette: fastapi'
            'python-starlette: fastapi'
            'python-fastapi: fastapi'

            'python-cryptography: encryption'

            'python-grpcio: grpc'
            'python-grpcio-tools: grpc'
            'python-grpcio-reflection: grpc'

            'python-opentelemetry-api: telemetry'
            'python-opentelemetry-sdk: telemetry'

            'python-sqlalchemy: postgresql'
            'python-greenlet: postgresql'
            'python-asyncpg: postgresql'

            'python-sqlalchemy: mysql'
            'python-greenlet: mysql'
            'python-aiomysql: mysql'

            'python-pyjwt: signing'

            'python-sqlalchemy: sqlite'
            'python-greenlet: sqlite'
            'python-aiosqlite: sqlite'

            'python-alembic: db-cli'

            'python-sqlalchemy: sql'
            'python-greenlet: sql'
            'python-asyncpg: sql'
            'python-aiomysql: sql'
            'python-aiosqlite: sql'

            'python-sse-starlette: all'
            'python-starlette: all'
            'python-fastapi: all'
            'python-sqlalchemy: all'
            'python-greenlet: all'
            'python-asyncpg: all'
            'python-aiomysql: all'
            'python-aiosqlite: all'
            'python-cryptography: all'
            'python-grpcio: all'
            'python-grpcio-tools: all'
            'python-grpcio-reflection: all'
            'python-opentelemetry-api: all'
            'python-opentelemetry-sdk: all'
            'python-pyjwt: all'
            'python-alembic: all')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('82f295e40a45e4aa5107033851c6913489e7bca323ac72bf56e094b49722816e')

build() {
  cd "a2a-python-$pkgver"
  export UV_DYNAMIC_VERSIONING_BYPASS=$pkgver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --deselect tests/integration/cross_version
  )
  cd "a2a-python-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}"
}

package() {
  cd "a2a-python-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
