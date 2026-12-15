# Maintainer: Florian Weßel <scrue@gmx.de>

pkgname=kicad-mcp-mixelpixx
pkgver=2.10.0
pkgrel=1
pkgdesc="mixelpixx's KiCAD-MCP-Server: AI-assisted PCB design with KiCad via the Model Context Protocol"
arch=('any')
url="https://github.com/mixelpixx/KiCAD-MCP-Server"
license=('MIT')
depends=(
  'nodejs'
  'python'
  'kicad'
  'python-kicad'
  'python-kicad-skip'
  'python-sexpdata'
  'python-pillow'
  'python-pymupdf'
  'python-cairosvg'
  'python-requests'
  'python-dotenv'
)
makedepends=('npm')
optdepends=(
  'java-runtime>=21: Freerouting autorouter (expects ~/.kicad-mcp/freerouting.jar)'
  'python-gobject: GUI driver via AT-SPI'
  'at-spi2-core: GUI driver via AT-SPI'
)
conflicts=('kicad-mcp')
replaces=('kicad-mcp')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0259f711743f6ae30e1e776d8dfd7287fa4684f80e204e8ef1230a20ae29912b')

build() {
  cd "KiCAD-MCP-Server-$pkgver"
  # `prepare` runs `tsc`, so the dev dependencies are needed here.
  npm ci --cache "$srcdir/npm-cache" --no-audit --no-fund
  npm prune --omit=dev --cache "$srcdir/npm-cache" --no-audit --no-fund
}

package() {
  cd "KiCAD-MCP-Server-$pkgver"
  local _dest="$pkgdir/usr/lib/kicad-mcp"

  install -d "$_dest"
  cp -r --no-preserve=ownership dist python config gui_driver_plugin node_modules package.json "$_dest/"
  find "$_dest/python" -name '__pycache__' -prune -exec rm -rf {} +
  rm "$_dest/python/test_ipc_backend.py"
  find "$_dest/node_modules" -type d -empty -delete

  # The install dir is read-only for users, so ship the bytecode.
  python -m compileall -q -d /usr/lib/kicad-mcp/python "$_dest/python"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/kicad-mcp" <<'EOF'
#!/bin/sh
exec /usr/bin/node /usr/lib/kicad-mcp/dist/index.js "$@"
EOF

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 config/linux-config.example.json "$pkgdir/usr/share/doc/$pkgname/linux-config.example.json"
}
