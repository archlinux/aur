# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=mifblender-mcp
pkgver=1.5.3
pkgrel=1
pkgdesc="Unofficial community package: MCP server and Blender add-on that let an AI assistant drive a running Blender. Issues go to github.com/mifsopo1/MifBlender"
arch=('any')
url="https://github.com/mifsopo1/MifBlender"
# The server is proprietary; the Blender add-on shipped inside the same sdist is MIT.
license=('LicenseRef-MifBlender')
# Every runtime requirement of mcp 1.x: the venv inherits the system interpreter and
# stdlib, so anything left undeclared would only work on a machine that happens to
# have it installed.
depends=('python' 'python-anyio' 'python-httpx' 'python-httpx-sse' 'python-jsonschema'
         'python-pydantic' 'python-pydantic-settings' 'python-pyjwt' 'python-cryptography'
         'python-multipart' 'python-sse-starlette' 'python-starlette'
         'python-typing_extensions' 'python-typing-inspection' 'uvicorn')
makedepends=('python-build' 'python-installer' 'python-hatchling')
# The server imports these inside try/except and degrades when they are absent;
# psutil, zstandard, numpy and OpenImageIO are covered by the Blender host, which
# ships all four in its own Python.
optdepends=(
  'blender: the add-on host, Blender 3.6 to 5.3'
  'python-pillow: JPEG stills and the Roblox texture sheets'
  'usd: pxr, for the USD hand-off operations'
  'python-websockets: websocket transport, for clients that use one'
)
_pkgname=mifblender_mcp
_mcpver=1.30.0
source=(
  "${pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${_pkgname}-${pkgver}.tar.gz"
  "mcp-${_mcpver}.tar.gz::https://files.pythonhosted.org/packages/source/m/mcp/mcp-${_mcpver}.tar.gz"
)
sha256sums=(
  '2f1593237f1c59a54c574fd0c902e0dc07d51e586ca37f7a78a80d94ab0f4179'
  '445414625fce5c295faa505bb11bacece661ab6f4028d57c935db57820b7a3e4'
)

# The server needs mcp 1.x (FastMCP), which Arch's python-mcp no longer provides:
# 2.x renamed the class, so a system dependency installs and then dies at import.
# A venv carrying both wheels keeps the server's own pin, with the interpreter,
# stdlib and already-packaged SDK dependencies satisfied by the system packages.
#
# Nothing upstream is patched, and both payloads are the PyPI sdists with their
# published checksums: mifblender's licence permits sharing the server only
# unchanged, through the official channels.

latestver() {
  curl -fsSL "https://pypi.org/pypi/${pkgname}/json" |
    python3 -c 'import json,sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  ( cd "mcp-${_mcpver}" && python -m build --wheel --no-isolation )
  ( cd "${_pkgname}-${pkgver}" && python -m build --wheel --no-isolation )
}

# Speaks JSON-RPC to the packaged server and reports whether it answers tools/list.
# Reads each reply instead of sleeping, so the verdict does not depend on timing;
# the timeout is a hang guard, not a delay.
_mcp_probe() {
  local interpreter="$1"
  cat >"${srcdir}/mcp-probe.py" <<'PY'
import json, signal, subprocess, sys

signal.alarm(int(sys.argv[2]))
proc = subprocess.Popen([sys.argv[1], "-u", "-m", "mifblender_mcp"],
                        stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                        stderr=subprocess.DEVNULL, text=True)


def send(message):
    proc.stdin.write(json.dumps(message) + "\n")
    proc.stdin.flush()


send({"jsonrpc": "2.0", "id": 1, "method": "initialize",
      "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                 "clientInfo": {"name": "check", "version": "0"}}})

answered = False
for line in proc.stdout:
    reply = json.loads(line)
    if reply.get("id") == 1:
        send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        send({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    elif reply.get("id") == 2:
        answered = "mif_call" in [tool["name"] for tool in reply["result"]["tools"]]
        break

proc.kill()
sys.exit(0 if answered else 1)
PY
  "${interpreter}" "${srcdir}/mcp-probe.py" "${interpreter}" 60 ||
    { printf 'error: the server did not answer tools/list\n' >&2; return 1; }
}

check() {
  cd "${srcdir}"
  rm -rf check-root
  python -m venv --system-site-packages check-root
  check-root/bin/pip install -q --no-index --no-compile --no-cache-dir \
    "mcp-${_mcpver}/dist/mcp-${_mcpver}-py3-none-any.whl" \
    "${_pkgname}-${pkgver}/dist/${_pkgname}-${pkgver}-py3-none-any.whl" || exit 1
  _mcp_probe "${srcdir}/check-root/bin/python" || exit 1
}

package() {
  cd "${srcdir}"

  python -m venv --system-site-packages "${pkgdir}/opt/${pkgname}"

  # No index, no network: both wheels are here and their dependencies resolve
  # against the system packages the venv inherits.
  "${pkgdir}/opt/${pkgname}/bin/pip" install -q \
    --no-index --no-compile --no-cache-dir --upgrade --no-warn-script-location \
    "mcp-${_mcpver}/dist/mcp-${_mcpver}-py3-none-any.whl" \
    "${_pkgname}-${pkgver}/dist/${_pkgname}-${pkgver}-py3-none-any.whl" || exit 1

  # The venv's python is a symlink to the interpreter that built it.
  ln -sf "/usr/bin/python$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')" \
    "${pkgdir}/opt/${pkgname}/bin/python"

  # Everything the venv created to set itself up is dropped: pip (its metadata
  # carries filenames outside the UTF-8 range, which breaks the archive), the
  # activation scripts, the console scripts whose shebangs name $pkgdir, and the
  # direct_url records that name $srcdir. What remains is the site-packages tree
  # plus the interpreter symlink the launcher uses.
  find "${pkgdir}/opt/${pkgname}/bin" -type f -delete
  find "${pkgdir}/opt/${pkgname}/bin" -mindepth 1 ! -name 'python*' -delete
  rm -rf "${pkgdir}/opt/${pkgname}/lib/python"*/site-packages/pip \
    "${pkgdir}/opt/${pkgname}/lib/python"*/site-packages/pip-*.dist-info
  find "${pkgdir}/opt/${pkgname}/lib" -name direct_url.json -delete
  rmdir "${pkgdir}/opt/${pkgname}/include" 2>/dev/null

  # Rewritten because the generated copy records the build path: this is the file
  # python reads to find its base interpreter and the system site-packages.
  printf '%s\n' 'home = /usr/bin' 'include-system-site-packages = true' \
    "version = $(python -c 'import platform; print(platform.python_version())')" \
    "executable = /usr/bin/python$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')" \
    >"${pkgdir}/opt/${pkgname}/pyvenv.cfg"

  install -d "${pkgdir}/usr/bin"
  printf '%s\n' '#!/bin/sh' "exec /opt/${pkgname}/bin/python -m ${_pkgname} \"\$@\"" \
    >"${pkgdir}/usr/bin/${pkgname}"
  chmod 755 "${pkgdir}/usr/bin/${pkgname}"

  install -Dm644 "${_pkgname}-${pkgver}/LICENSE.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
  install -Dm644 "${_pkgname}-${pkgver}/src/${_pkgname}/mcp-server/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/mcp-server-LICENSE"
  install -Dm644 "${_pkgname}-${pkgver}/src/${_pkgname}/blender-addon/MifBlender/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/blender-addon-LICENSE"
}
