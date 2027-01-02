# Maintainer: agony <27015 at riseup dot net>

pkgname=mcp-inspector
pkgver=2.22.0
pkgrel=1
pkgdesc='Visual testing tool for MCP servers'
arch=('x86_64' 'aarch64')
url='https://github.com/modelcontextprotocol/inspector'
license=('Apache-2.0 AND MIT AND CC-BY-4.0')
depends=('glibc' 'libgcc' 'nodejs')
makedepends=('npm')
source=("https://registry.npmjs.org/@modelcontextprotocol/inspector/-/inspector-${pkgver}.tgz"
        "${pkgname}-${pkgver}-package-lock.json::https://raw.githubusercontent.com/modelcontextprotocol/inspector/${pkgver}/package-lock.json")
sha256sums=('71bdf277142ff886403f244897a4238209a2d39b1c7eeec2abbb2fce2858161d'
            '8f12da305e923db5c79b4d2848b846f61e6071f9d4dfe3b9f089485697abe222')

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
