# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=mifblender-mcp
pkgver=1.5.3
pkgrel=2
pkgdesc="Unofficial community package: MCP server and Blender add-on that let an AI assistant drive a running Blender. Issues go to github.com/mifsopo1/MifBlender"
arch=('any')
url="https://github.com/mifsopo1/MifBlender"
# The server is proprietary; the Blender add-on shipped inside the same sdist is MIT.
license=('LicenseRef-MifBlender')
depends=('python' 'python-mcp1' 'python-pydantic' 'python-typing_extensions')
makedepends=('python-build' 'python-installer' 'python-hatchling')
# Optional by construction: the server imports these inside try/except and degrades
# without them. psutil, zstandard, numpy and OpenImageIO are not listed because they
# come from Blender's own Python, which is where the add-on runs.
optdepends=(
  'blender: the add-on host, Blender 3.6 to 5.3'
  'python-pillow: JPEG stills and the Roblox texture sheets'
  'usd: pxr, for the USD hand-off operations'
)
_pkgname=mifblender_mcp
source=("${pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${_pkgname}-${pkgver}.tar.gz")
sha256sums=('2f1593237f1c59a54c574fd0c902e0dc07d51e586ca37f7a78a80d94ab0f4179')

# The server needs mcp 1.x (FastMCP), which upstream pins as `mcp<1.31`. AUR's
# python-mcp1 provides that API and conflicts with python-mcp 2.x, so installing
# this package removes the 2.x SDK: the two cannot be installed side by side.
#
# Nothing upstream is patched; the payload is the PyPI sdist with its published
# checksum, because mifblender's licence permits sharing the server only
# unchanged, through the official channels.

latestver() {
  curl -fsSL "https://pypi.org/pypi/${pkgname}/json" |
    python3 -c 'import json,sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  cd "${_pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_pkgname}-${pkgver}"
  local site
  rm -rf "${srcdir}/check-root"
  python -m installer --destdir="${srcdir}/check-root" dist/*.whl || exit 1
  site="${srcdir}/check-root/usr/lib/python$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')/site-packages"

  # The throwaway root must win over any mifblender already installed here.
  PYTHONPATH="${site}${PYTHONPATH:+:$PYTHONPATH}" python -c 'import mifblender_mcp; print(mifblender_mcp.__version__)' || exit 1

  # Written to a file and read afterwards: a `| grep -q` exits on the first match
  # and fails the pipeline on the writer's SIGPIPE instead of on the reply. The
  # trailing sleep holds stdin open, because the server shuts down on EOF and the
  # tools/list answer would never be produced.
  {
    printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"0"}}}'
    printf '%s\n' '{"jsonrpc":"2.0","method":"notifications/initialized"}'
    printf '%s\n' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
    sleep 2
  } | PYTHONPATH="${site}${PYTHONPATH:+:$PYTHONPATH}" python -u -m "${_pkgname}" >"${srcdir}/check-mcp.json"
  grep -q '"mif_call"' "${srcdir}/check-mcp.json" ||
    { printf 'error: MCP server did not answer tools/list\n' >&2; exit 1; }
}

package() {
  cd "${_pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -Dm644 LICENSE.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
  install -Dm644 src/${_pkgname}/mcp-server/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/mcp-server-LICENSE"
  install -Dm644 src/${_pkgname}/blender-addon/MifBlender/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/blender-addon-LICENSE"
}
