# Maintainer: agony <27015 at riseup dot net>

pkgname=mcp-inspector
pkgver=2.18.0
pkgrel=1
pkgdesc='Visual testing tool for MCP servers'
arch=('x86_64' 'aarch64')
url='https://github.com/modelcontextprotocol/inspector'
license=('Apache-2.0 AND MIT AND CC-BY-4.0')
depends=('glibc' 'libgcc' 'nodejs')
makedepends=('npm')
source=("https://registry.npmjs.org/@modelcontextprotocol/inspector/-/inspector-${pkgver}.tgz"
        "${pkgname}-${pkgver}-package-lock.json::https://raw.githubusercontent.com/modelcontextprotocol/inspector/${pkgver}/package-lock.json")
sha256sums=('5fbd86948895e66282d4ea685835ffcdbbce0ff8d4abdcc2e4c722fc66f66e6c'
            '1986f9b019c5b8cb5d7d3c6931198c0fc94056ba48b876f72ffe081ce6d8b65c')

prepare() {
  cd package
  cp "${srcdir}/${pkgname}-${pkgver}-package-lock.json" package-lock.json
}

build() {
  cd package
  npm ci --omit=dev --ignore-scripts --cache "${srcdir}/npm-cache" --no-fund --no-audit
  chmod 755 clients/launcher/build/index.js clients/mcpdo/build/mcp-bin.js
}

check() {
  cd package
  [[ "$(clients/launcher/build/index.js --version)" == "${pkgver}" ]]
  [[ "$(clients/mcpdo/build/mcp-bin.js --version)" == "${pkgver}" ]]
  [[ "$(printf '{"mcpServers": {"demo": {"command": "demo-server", "args": ["--name", "demo"]}}}' | clients/mcpdo/build/mcp-bin.js --plain --config /dev/stdin servers/list)" == 'Servers (1):
Source: config /dev/stdin
* `demo` [stdio] demo-server --name demo' ]]
}

package() {
  local _dir="${pkgdir}/usr/lib/node_modules/@modelcontextprotocol/inspector"
  install -d "${pkgdir}/usr/lib/node_modules/@modelcontextprotocol" "${pkgdir}/usr/bin"
  cp -a package "${_dir}"
  rm "${_dir}/README.md"
  # The lockfile entries of lightningcss lack a libc field, so npm also
  # installs its musl build, which cannot load on Arch.
  rm -r "${_dir}"/node_modules/lightningcss-linux-*-musl
  ln -s ../lib/node_modules/@modelcontextprotocol/inspector/clients/launcher/build/index.js "${pkgdir}/usr/bin/mcp-inspector"
  ln -s ../lib/node_modules/@modelcontextprotocol/inspector/clients/launcher/build/index.js "${pkgdir}/usr/bin/inspector"
  ln -s ../lib/node_modules/@modelcontextprotocol/inspector/clients/mcpdo/build/mcp-bin.js "${pkgdir}/usr/bin/mcpdo"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s /usr/lib/node_modules/@modelcontextprotocol/inspector/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
