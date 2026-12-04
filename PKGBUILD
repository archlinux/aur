# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=blenderwright
pkgver=3.1.1
pkgrel=1
pkgdesc="MCP server and add-on for controlling Blender over an authenticated local connection"
arch=('any')
url="https://blenderwright.holdmybeer.gg/"
license=('MIT')
depends=('python' 'python-mcp1>=1.26' 'python-pydantic')
makedepends=('python-build' 'python-hatchling' 'python-installer')
optdepends=('blender: Blender 5.2 or newer for the add-on'
            'python-ollama: built-in Ollama chat client')
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/${pkgname}/${pkgname}-${pkgver}.tar.gz"
        "${pkgname}-addon-${pkgver}.zip::https://github.com/HoldMyBeer-gg/${pkgname}/releases/download/v${pkgver}/${pkgname}-${pkgver}.zip"
        'README.arch.md')
noextract=("${pkgname}-addon-${pkgver}.zip")
sha256sums=('0bc35b4f27d84207b169d2d1b58d9e8ecd9532266fa719fbfbfa39db1f28a143'
            '9abf165012266ffa2dce0b1d6bf26c40aa98b5c27c6791cc89250f77e4f76366'
            '9f666000236d98fc612ac60074635f443f051a275bc5baa4d5a24994fc595e75')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${pkgname}/json" |
    python -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  cd "${pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${pkgname}-${pkgver}"
  local checkroot="${srcdir}/check-root"
  local purelib
  purelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  rm -rf "${checkroot}"
  python -m installer --destdir="${checkroot}" dist/*.whl

  HOME="${checkroot}" PYTHONNOUSERSITE=1 PYTHONPATH="${checkroot}${purelib}" \
    python - "${checkroot}/usr/bin/${pkgname}" "${pkgver}" "${srcdir}/${noextract[0]}" <<'PY'
import asyncio
import os
import sys
import tomllib
import zipfile
from importlib.metadata import version

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def check():
    executable, expected_version, addon = sys.argv[1:]
    assert version("blenderwright") == expected_version
    with zipfile.ZipFile(addon) as bundle:
        manifest = tomllib.loads(bundle.read("blender_manifest.toml").decode())
    assert (manifest["id"], manifest["version"]) == ("blenderwright", expected_version)
    server = StdioServerParameters(command=executable, args=["--toolsets", "core"],
                                  env={"HOME": os.environ["HOME"], "PYTHONPATH": os.environ["PYTHONPATH"],
                                       "PYTHONNOUSERSITE": "1"})
    async with asyncio.timeout(30), stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            assert (await session.initialize()).serverInfo.name == "blenderwright"
            tools = {tool.name for tool in (await session.list_tools()).tools}
            assert "get_scene_info" in tools and "execute_blender_code" not in tools, tools

asyncio.run(check())
PY
}

package() {
  cd "${pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 "${srcdir}/${noextract[0]}" "${pkgdir}/usr/share/${pkgname}/${pkgname}.zip"
  install -Dm644 "${srcdir}/README.arch.md" "${pkgdir}/usr/share/doc/${pkgname}/README.arch.md"
  install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
