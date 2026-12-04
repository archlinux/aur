# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=blender-mcp
pkgver=1.0.3
pkgrel=1
pkgdesc="MCP server and Blender add-on for natural-language Blender control"
arch=('any')
url="https://www.blender.org/lab/mcp-server/"
license=('GPL-3.0-or-later')
depends=('python' 'python-docutils' 'python-mcp1' 'python-starlette' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-setuptools')
optdepends=('blender>=5.1: Blender add-on host')
conflicts=('blender-mcp-git')
source=("${pkgname}-${pkgver}.mcpb::https://projects.blender.org/lab/blender_mcp/releases/download/v${pkgver}/blender-${pkgver}.mcpb"
        "${pkgname}-addon-${pkgver}.zip::https://projects.blender.org/lab/blender_mcp/releases/download/v${pkgver}/mcp-${pkgver}.zip")
sha256sums=('d6fe04dd17767f7c7fb452142f1f0e6787db575db49f3976a166142683b5b97e'
            'a7a9da816192502e5a0a202a396444e266b47d8fc4f74ad4698048bd43040707')
noextract=("${pkgname}-addon-${pkgver}.zip")

latestver() {
  curl -fsSL 'https://projects.blender.org/api/v1/repos/lab/blender_mcp/releases?limit=10' |
    python3 -c 'import json,sys; print("\n".join(r["tag_name"] for r in json.load(sys.stdin) if not r["prerelease"]))' |
    sed 's/^v//' | sort -V | tail -1
}

prepare() {
  rm -rf "${srcdir}/server"
  mkdir -p "${srcdir}/server"
  bsdtar -xf "${srcdir}/${pkgname}-${pkgver}.mcpb" -C "${srcdir}/server"
}

build() {
  cd "${srcdir}/server"
  python3 -m build --wheel --no-isolation --outdir dist
}

check() {
  cd "${srcdir}/server"
  local checkroot site_packages
  checkroot="${srcdir}/check-root"
  site_packages="$(python3 -c 'import os,sysconfig; print(os.path.relpath(sysconfig.get_path("purelib"), "/usr"))')"
  rm -rf "${checkroot}"
  python3 -m installer --destdir="${checkroot}" dist/*.whl
  export PYTHONPATH="${checkroot}/${site_packages}${PYTHONPATH:+:$PYTHONPATH}"
  python3 -m blmcp --help | grep -q 'MCP server for Blender.'
  python3 - "${pkgver}" "${srcdir}/${pkgname}-addon-${pkgver}.zip" <<'PY'
import json
import pathlib
import subprocess
import sys
import tomllib
import zipfile

import blmcp

pkgver, addon = sys.argv[1], sys.argv[2]
assert len(list(pathlib.Path(blmcp.__file__).parent.joinpath("data/api").glob("*.rst"))) > 1000
with zipfile.ZipFile(addon) as z:
    assert tomllib.loads(z.read("blender_manifest.toml").decode())["version"] == pkgver

proc = subprocess.Popen([sys.executable, "-m", "blmcp"], stdin=subprocess.PIPE,
                        stdout=subprocess.PIPE, text=True)
request = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2025-03-26", "capabilities": {},
    "clientInfo": {"name": "pkGBUILD-check", "version": "1"}}}
proc.stdin.write(json.dumps(request) + "\n")
proc.stdin.flush()
reply = json.loads(proc.stdout.readline())
proc.terminate()
proc.wait()
assert reply["result"]["serverInfo"]["name"] == "blender-mcp"
PY
}

package() {
  cd "${srcdir}/server"
  python3 -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 "${srcdir}/${pkgname}-addon-${pkgver}.zip" \
    "${pkgdir}/usr/share/${pkgname}/${pkgname}-addon.zip"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
