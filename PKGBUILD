# Maintainer: Daniel Kozak <kozzi11@gmail.com>

pkgname=python-agent-client-protocol10
pkgver=1.0.0
pkgrel=1
pkgdesc='Python SDK for ACP clients and agents'
arch=('any')
url='https://github.com/agentclientprotocol/python-sdk'
license=(Apache-2.0)
provides=("python-agent-client-protocol=${pkgver}")
conflicts=('python-agent-client-protocol')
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
b2sums=('c2e5a4af06af2b8c407e0d72d3ce1935de07adfbeaeed20268227ec22fcdd3c57688142edd8033c41defc1d65fc89ba229e2ed9643d239a8d996cb01c8e51fb8')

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
