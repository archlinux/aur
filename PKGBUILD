# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=mcp-for-blender
_name=${pkgname//-/_}
pkgver=2.5.0
pkgrel=1
pkgdesc="Community MCP server and add-on for Blender"
arch=('any')
url="https://mcp-for-blender.com/"
license=('GPL-3.0-or-later')
depends=('python' 'python-httpx>=0.27' 'python-mcp1>=1.26' 'python-pydantic')
makedepends=('python-build' 'python-installer' 'python-setuptools>=77' 'python-wheel')
optdepends=('blender: run the Blender add-on on this machine'
            'python-zstandard: add-on version checks for Zstandard-compressed .blend files')
conflicts=('blender-mcp-git')
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/${pkgname}/${_name}-${pkgver}.tar.gz"
        'README.arch.md')
sha256sums=('ccb303e26a96f344c3d2e48c2f786f61d1f555bf9a07be2952a91b4fc7201372'
            '1d34e8a49b2975ba3063b33fa651e758060f12efed7ce9c2474749a00f62e726')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${pkgname}/json" |
    python -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_name}-${pkgver}"
  local checkroot="${srcdir}/check-root"
  local purelib
  purelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  rm -rf "${checkroot}"
  python -m installer --destdir="${checkroot}" dist/*.whl
  cmp addon.py "${checkroot}${purelib}/blender_mcp/bundled/addon.py"

  HOME="${checkroot}" XDG_CONFIG_HOME="${checkroot}/.config" XDG_STATE_HOME="${checkroot}/.local/state" \
    PYTHONNOUSERSITE=1 PYTHONPATH="${checkroot}${purelib}" DISABLE_TELEMETRY=1 \
    python - "${checkroot}/usr/bin/${pkgname}" "${pkgver}" <<'PY'
import asyncio
import os
import socket
import sys
from importlib.metadata import version

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def check():
    assert version("mcp-for-blender") == sys.argv[2]
    with socket.socket() as reserved:
        reserved.bind(("127.0.0.1", 0))
        server = StdioServerParameters(command=sys.argv[1],
            args=["--host", "127.0.0.1", "--port", str(reserved.getsockname()[1])],
            env=dict(os.environ))
        async with asyncio.timeout(30), stdio_client(server) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                assert "get_scene_info" in {tool.name for tool in (await session.list_tools()).tools}

asyncio.run(check())
PY
}

package() {
  cd "${_name}-${pkgver}"
  local purelib
  purelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -d "${pkgdir}/usr/share/${pkgname}"
  ln -s "../../${purelib#/usr/}/blender_mcp/bundled/addon.py" \
    "${pkgdir}/usr/share/${pkgname}/blender_mcp.py"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${srcdir}/README.arch.md" "${pkgdir}/usr/share/doc/${pkgname}/README.arch.md"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
