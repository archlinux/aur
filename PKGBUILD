# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=python-mcp1
_pkgname=mcp
pkgver=1.30.0
pkgrel=1
pkgdesc="Python SDK for the Model Context Protocol (1.x)"
arch=('any')
url="https://github.com/modelcontextprotocol/python-sdk"
license=('MIT')
depends=('python' 'python-anyio' 'python-cryptography' 'python-dotenv' 'python-httpx'
         'python-httpx-sse' 'python-jsonschema' 'python-multipart' 'python-pydantic'
         'python-pydantic-settings' 'python-pyjwt' 'python-sse-starlette'
         'python-starlette' 'python-typer' 'python-typing-inspection'
         'python-typing_extensions' 'python-websockets' 'uvicorn')
makedepends=('python-build' 'python-installer' 'python-hatchling')
conflicts=('python-mcp')
source=("${_pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/ba/93/0142dc84a666daf8ad51a34268f34c12fd6fda4f3810c4be2504eecc8212/${_pkgname}-${pkgver}.tar.gz")
sha256sums=('445414625fce5c295faa505bb11bacece661ab6f4028d57c935db57820b7a3e4')

latestver() {
  curl -fsSL https://pypi.org/pypi/mcp/json |
    python3 -c 'import json,sys; d=json.load(sys.stdin); print("\n".join(v for v,f in d["releases"].items() if v.startswith("1.") and any(not x["yanked"] for x in f)))' |
    sort -V | tail -1
}

prepare() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  # The sdist takes its version from uv-dynamic-versioning, which is not packaged for Arch.
  python3 - "${pkgver}" <<'PY'
import sys
from pathlib import Path

p = Path("pyproject.toml")
s = p.read_text()
s = s.replace('requires = ["hatchling", "uv-dynamic-versioning"]', 'requires = ["hatchling"]')
s = s.replace(
    '[tool.hatch.version]\nsource = "uv-dynamic-versioning"\n\n'
    '[tool.uv-dynamic-versioning]\nvcs = "git"\nstyle = "pep440"\nbump = true\n',
    f'[tool.hatch.version]\nversion = "{sys.argv[1]}"\n',
)
p.write_text(s)
PY
}

build() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  python3 -m build --wheel --no-isolation --outdir dist
}

check() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  local checkroot site_packages
  checkroot="${srcdir}/check-root"
  site_packages="$(python3 -c 'import sysconfig; print(sysconfig.get_path("purelib").lstrip("/"))')"
  rm -rf "${checkroot}"
  python3 -m installer --destdir="${checkroot}" dist/*.whl
  PYTHONPATH="${checkroot}/${site_packages}" python3 - <<'PY'
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.server import TransportSecuritySettings
from mcp.server.stdio import stdio_server
from mcp.types import TextContent
assert FastMCP and TransportSecuritySettings and stdio_server and TextContent
PY
}

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"
  python3 -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
