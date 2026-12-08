# Maintainer: agony <27015 at riseup dot net>

pkgname=dockerhub-mcp
pkgver=0.19.0
pkgrel=1
pkgdesc='MCP server for Docker Hub image search, repository and tag management'
arch=('any')
url='https://github.com/docker/hub-mcp'
license=('Apache-2.0')
depends=('nodejs>=22')
makedepends=('npm')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgname}/v${pkgver}.tar.gz"
        "${pkgname}.js")
sha256sums=('cf153d5efc0f1aa9a7ac1f67c1d96f42a16bd25e0f4bd1d6f92e9faaae799aed'
            'c19451c9e1f120235bb463645d60271ca886a2aa865f200ccfd87850a36bc1db')

_npm_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export npm_config_cache="${srcdir}/npm-cache"
  export npm_config_allow_git=root
  mkdir -p "${HOME}"
}

prepare() {
  cd "hub-mcp-${pkgname}-v${pkgver}"
  _npm_env
  npm install --package-lock-only --ignore-scripts --no-audit --no-fund
  npm ci --ignore-scripts --no-audit --no-fund
}

build() {
  cd "hub-mcp-${pkgname}-v${pkgver}"
  _npm_env
  npm run build
  rm -rf "${srcdir}/stage"
  mkdir "${srcdir}/stage"
  cp -a dist package.json package-lock.json node_modules "${srcdir}/stage/"
  cd "${srcdir}/stage"
  npm prune --omit=dev --ignore-scripts --no-audit --no-fund
  find node_modules -mindepth 1 -maxdepth 1 -type d -empty -delete
  rm package-lock.json
}

check() {
  cd "hub-mcp-${pkgname}-v${pkgver}"
  _npm_env
  npm test
}

package() {
  install -d "${pkgdir}/usr/lib"
  cp -a "${srcdir}/stage" "${pkgdir}/usr/lib/${pkgname}"
  install -Dm755 "${pkgname}.js" "${pkgdir}/usr/bin/${pkgname}"
}
