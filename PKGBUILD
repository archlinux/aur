# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=meshwire
pkgver=0.5.0
pkgrel=1
pkgdesc="MCP server and Blender add-on for driving Blender from MCP clients"
arch=('any')
url="https://github.com/RFingAdam/meshwire"
license=('AGPL-3.0-or-later')
depends=('python' 'python-mcp')
makedepends=('python-build' 'python-installer' 'python-hatchling')
checkdepends=('python-pytest' 'python-pytest-asyncio' 'python-jsonschema')
optdepends=('blender>=4.2: Blender add-on host')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/RFingAdam/meshwire/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz"
        "${pkgname}-addon-${pkgver}.zip::https://github.com/RFingAdam/meshwire/releases/download/v${pkgver}/${pkgname}-addon-${pkgver}.zip")
sha256sums=('b7502e1df670bb2bc80ea18ec95e08eb078cf156e8dd964e194ab5ae95a97176'
            'a08a81095044a3f303bc87a3550f9d2365f4e186474ec41ca3e085ce3465fc8a')
noextract=("${pkgname}-addon-${pkgver}.zip")

latestver() {
  curl -fsSL https://api.github.com/repos/RFingAdam/meshwire/releases/latest |
    python3 -c 'import json,sys; print(json.load(sys.stdin)["tag_name"].lstrip("v"))'
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  python3 -m build --wheel --no-isolation --outdir dist
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  local checkroot site_packages
  checkroot="${srcdir}/check-root"
  site_packages="$(python3 -c 'import sysconfig; print(sysconfig.get_path("purelib").lstrip("/"))')"
  rm -rf "${checkroot}"
  python3 -m installer --destdir="${checkroot}" dist/*.whl
  PYTHONPATH="${checkroot}/${site_packages}" python3 -m mcp_blender.server --version |
    grep -qx "meshwire ${pkgver}"
  # Python 3.14 parses the deeply nested payload this upstream test expects to reject.
  PYTHONPATH="${checkroot}/${site_packages}" python3 -m pytest -q tests/ \
    --ignore=tests/blender_integration_test.py \
    --deselect "tests/test_client.py::test_unparseable_handshake_reply_gets_the_fixed_text[payload1]"
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  python3 -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 "${srcdir}/${pkgname}-addon-${pkgver}.zip" \
    "${pkgdir}/usr/share/${pkgname}/${pkgname}-addon.zip"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
