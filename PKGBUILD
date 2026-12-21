# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=python-agent-client-protocol
pkgver=1.1.0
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
sha512sums=('46ca0ccd6783a232974d25581bcf1bef810ac2a7c9f4d8df8545dd0c844f9848df46790106cd5155e4d6f35334ee9ba76ed8e36154db7fdd68f347868371dc16')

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
    PYTHONPATH="$PWD/src" python -m pytest \
        --ignore=tests/test_gen_all.py \
        --deselect tests/test_rpc.py::test_spawn_agent_process_roundtrip
}

package() {
    cd "python-sdk-${pkgver}"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
