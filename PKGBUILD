# Maintainer: Daniel Kozak <kozzi11@gmail.com>
# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=python-agent-client-protocol
pkgver=1.2.0
pkgrel=1
pkgdesc='Python SDK for ACP clients and agents'
arch=('any')
url='https://github.com/agentclientprotocol/python-sdk'
license=(Apache-2.0)
depends=(
    "python"
    "python-pydantic"
)
makedepends=(
    "python-build"
    "python-installer"
    "python-pdm-backend"
)
checkdepends=(
    "python-dotenv"
    "python-h2"
    "python-httpx2"
    "python-pytest"
    "python-pytest-asyncio"
    "python-starlette"
    "python-websockets"
    "uvicorn"
)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/agentclientprotocol/python-sdk/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('58030497ab6b2254f6e688a56672d8a0dd3d64451c493b10b2f6a4a4ef03ce9c2200a8743fdf9eeb8778e3e58953fbbdc9dbdd11285052e068c50beea727b7f5')

prepare() {
    cd "python-sdk-${pkgver}"
    sed -i "s/^version = \".*\"/version = \"${pkgver}\"/" pyproject.toml
}

build() {
    cd "python-sdk-${pkgver}"
    python -m build --wheel --no-isolation
}

check() {
    cd "python-sdk-${pkgver}"
    # Tests spawn child processes via spawn_stdio_transport(), which strips
    # PYTHONPATH from the child environment, so children import acp from
    # site-packages. Install the built wheel into a venv and run pytest with
    # that python so both parent and children test the code being packaged.
    python -m venv --system-site-packages --without-pip "$srcdir/.check-venv"
    "$srcdir/.check-venv/bin/python" -m installer dist/*.whl
    "$srcdir/.check-venv/bin/python" -m pytest \
        --ignore=tests/test_gen_all.py
}

package() {
    cd "python-sdk-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
