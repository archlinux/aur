# Maintainer: Daniel Kozak <kozzi11@gmail.com>

pkgname=python-agent-client-protocol11
pkgver=1.1.0
pkgrel=1
pkgdesc='Python SDK for ACP clients and agents 1.1.0 protocol version'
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

options+=('!debug')

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/agentclientprotocol/python-sdk/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('7503ee1feac5e213ee817e35b49cf8c35439d70e6660d115db9834a147ef083684bfdb3d960608eaaf0ab88d9e0eedf73dfdc960de4d32f23ef7c2092c07fd7a')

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
