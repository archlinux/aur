pkgname=rea-agents-git
pkgver=7.0.0.r12169.769753f140
pkgrel=1
pkgdesc="Reverse engineer anything from your terminal or agent with one CLI and MCP server (git version)"
arch=('x86_64')
url="https://github.com/morluto/rea"
license=('MIT')
depends=('nodejs>=22.23.4' 'npm')
makedepends=('git')
provides=('rea-agents')
conflicts=('rea-agents')
optdepends=(
  'hopper4: native binary analysis (Hopper provider, AUR, commercial)'
  'ghidra: native binary analysis (Ghidra provider)'
  'jadx: Android APK analysis'
  'android-apktool: Android resource decoding'
  'android-tools: ADB device analysis'
  'python-pwntools: offline ELF layout, EVM bytecode and recorded-crash analysis'
  'pwndbg: optional recorded-crash debugging'
  'mitmproxy: native mitmproxy capture imports'
  'chromium: browser and web capture analysis'
)
# Upstream source builds refuse to run unless Node matches .nvmrc exactly,
# so the pinned Node release is vendored for build time only.
_nodever=24.22.1
source=("${pkgname}::git+https://github.com/morluto/rea.git"
        "node-v${_nodever}-linux-x64.tar.xz::https://nodejs.org/dist/v${_nodever}/node-v${_nodever}-linux-x64.tar.xz")
sha256sums=('SKIP'
            '6c172a9ab6718f7b801fb5a7bd486af2ee5e32758086a04b84fcce2aa77095e6')

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "%s.r%s.%s" \
    "$(node -p "require('./package.json').version")" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

build() {
  cd "${srcdir}/${pkgname}"
  export PATH="${srcdir}/node-v${_nodever}-linux-x64/bin:${PATH}"
  npm ci --no-audit --no-fund
  npm run build
}

package() {
  cd "${srcdir}/${pkgname}"

  # Built artifacts are in dist/; drop development dependencies so only the
  # runtime tree ships.
  npm prune --omit=dev --no-audit --no-fund

  # Same payload `npm publish` would produce (respects package.json "files").
  rm -rf "${srcdir}/pack"
  mkdir -p "${srcdir}/pack"
  npm pack --ignore-scripts --pack-destination "${srcdir}/pack" >/dev/null
  bsdtar -xzf "${srcdir}/pack/${pkgname%-git}-"*.tgz -C "${srcdir}/pack"

  install -d "${pkgdir}/usr/lib/node_modules/rea-agents"
  cp -a "${srcdir}/pack/package/." "${pkgdir}/usr/lib/node_modules/rea-agents/"
  cp -a node_modules "${pkgdir}/usr/lib/node_modules/rea-agents/node_modules"

  install -d "${pkgdir}/usr/bin"
  ln -s ../lib/node_modules/rea-agents/scripts/rea.mjs "${pkgdir}/usr/bin/rea"
  ln -s rea "${pkgdir}/usr/bin/rea-agents"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
