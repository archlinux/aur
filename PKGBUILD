# Maintainer: agony <27015 at riseup dot net>

pkgname=mcp-inspector
pkgver=2.19.0
pkgrel=1
pkgdesc='Visual testing tool for MCP servers'
arch=('x86_64' 'aarch64')
url='https://github.com/modelcontextprotocol/inspector'
license=('Apache-2.0 AND MIT AND CC-BY-4.0')
depends=('glibc' 'libgcc' 'nodejs')
makedepends=('npm')
source=("https://registry.npmjs.org/@modelcontextprotocol/inspector/-/inspector-${pkgver}.tgz"
        "${pkgname}-${pkgver}-package-lock.json::https://raw.githubusercontent.com/modelcontextprotocol/inspector/${pkgver}/package-lock.json")
sha256sums=('3c5512bcbce51de3c0c7a158519d2361a86b7a26ff58a7b311d8632ff246c88c'
            'a13f9f9bbb35933a0a254e578a1e4dbfa6adbc8dacb5dce74ccb5771656107c0')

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
