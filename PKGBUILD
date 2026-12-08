# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=nanobanana-mcp-server
_name=${pkgname//-/_}
pkgver=0.4.7
pkgrel=1
pkgdesc="MCP server for AI image generation with Google Gemini models"
arch=('any')
url="https://github.com/zhongweili/nanobanana-mcp-server"
license=('MIT')
depends=('python' 'python-fastmcp>=4' 'python-mcp' 'python-google-genai' 'python-pillow'
         'python-pydantic' 'python-dotenv')
makedepends=('python-build' 'python-hatchling' 'python-installer' 'python-wheel')
# fastmcp 4 moved ToolResult from fastmcp.tools.tool to fastmcp.tools.base. Upstream still caps
# fastmcp below 3, so without this patch its four tool modules fail at import and the server cannot
# start; the lower bound on python-fastmcp follows from the patched import path.
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/${pkgname}/${_name}-${pkgver}.tar.gz"
        'fastmcp-4-toolresult-import.patch')
sha256sums=('845f089d6d5406373224ff9a8333e5a72d06bb4c61e1ee848c98dbda9bf35ecf'
            'cc7da8e1fc3d4f24cbd0c4a0257be0d1fe753b65d93e79aaac4039224011073c')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${pkgname}/json" |
    python -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

prepare() {
  cd "${_name}-${pkgver}"
  patch -Np1 -i "${srcdir}/fastmcp-4-toolresult-import.patch"
}

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

# Upstream's suite asserts against fastmcp 2 internals (FastMCP._tool_manager), which 4.x removed, so
# it cannot run against the fastmcp this package depends on. Instead the installed surface is
# imported and a real MCP session is driven against the installed entry point, exercising tool
# registration and a tool call that returns a ToolResult.
check() {
  cd "${_name}-${pkgver}"
  local checkroot="${srcdir}/check-root"
  local purelib
  purelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  rm -rf "${checkroot}"
  python -m installer --destdir="${checkroot}" dist/*.whl || {
    printf 'error: installing the built wheel into the check root failed\n' >&2
    exit 1
  }

  PYTHONNOUSERSITE=1 PYTHONPATH="${checkroot}${purelib}" python - "${pkgver}" <<'PY' || exit 1
import importlib
import pkgutil
import sys
from importlib.metadata import version

if version("nanobanana-mcp-server") != sys.argv[1]:
    sys.exit("error: installed version does not match pkgver")

import nanobanana_mcp_server as package

failed = []
for module in pkgutil.walk_packages(package.__path__, package.__name__ + "."):
    try:
        importlib.import_module(module.name)
    except Exception as exc:
        failed.append(f"{module.name}: {exc!r}")
if failed:
    sys.exit("error: shipped modules fail to import:\n  " + "\n  ".join(failed))
PY

  HOME="${checkroot}" XDG_CONFIG_HOME="${checkroot}/.config" XDG_CACHE_HOME="${checkroot}/.cache" \
    IMAGE_OUTPUT_DIR="${checkroot}/out" GEMINI_API_KEY="check-only" \
    PYTHONNOUSERSITE=1 PYTHONPATH="${checkroot}${purelib}" \
    python - "${checkroot}/usr/bin/${pkgname}" <<'PY' || exit 1
import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

EXPECTED_TOOLS = {"generate_image", "upload_file", "show_output_stats", "maintenance"}


async def check() -> None:
    server = StdioServerParameters(command=sys.argv[1], args=[], env=dict(os.environ))
    async with asyncio.timeout(60), stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = {tool.name for tool in (await session.list_tools()).tools}
            if not EXPECTED_TOOLS <= tools:
                raise SystemExit(f"error: missing MCP tools: {sorted(EXPECTED_TOOLS - tools)}")
            result = await session.call_tool("show_output_stats", {})
            if result.is_error:
                raise SystemExit(f"error: show_output_stats failed: {result.content}")
            if not result.structured_content:
                raise SystemExit("error: show_output_stats returned no structured content")


asyncio.run(check())
PY
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
