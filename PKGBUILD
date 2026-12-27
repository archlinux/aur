# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-kicad-mcp-pro
_name=${pkgname#python-}
pkgver=4.42.0
pkgrel=1
pkgdesc="A Model Context Protocol server for KiCad EDA workflows"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/oaslananka/kicad-mcp-pro"
_pydeps=(
    anyio
    authlib
    click
    cryptography
    defusedxml
    dotenv
    httpx
    httpx2
    idna
    jsonschema
    mcp
    opentelemetry-api
    opentelemetry-exporter-otlp
    opentelemetry-sdk
    packaging
    pillow
    protobuf
    pydantic
    pydantic-settings
    pyjwt
    pystray
    resvg_py
    rich
    sexpdata
    starlette
    structlog
    typer
    urllib3
    watchfiles
    websockets
    yaml

    # AUR
    kicad            # provides kicad-python
    kicad-sch-api
)
depends=(
    'python'
    "${_pydeps[@]/#/python-}"
    uvicorn
)
makedepends=(
    'git'
    'python-hatchling'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
optdepends=(
    'python-numpy: simulation'
    'python-gitpython: vcs'
    'docker: freerouting'
    'freerouting'
)
license=('AGPL-3.0-only')
source=("${_name}::git+${url}.git#tag=mcp-server-v$pkgver")
sha256sums=('d1faffe03e646a69e22c4a6b884c525a86101328385dbc7dd190932a3f42ef80')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
