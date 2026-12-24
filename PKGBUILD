# Maintainer: Amin Vakil <info AT aminvakil DOT com>

_pkgname=pi
pkgname=pi-coding-agent
pkgver=1.11.0
pkgrel=2
pkgdesc="AI coding agent for the terminal — minimal, extensible and optimized for tool use"
arch=('x86_64' 'aarch64')
url="https://github.com/earendil-works/pi"
license=('MIT')
depends=('nodejs>=22')
makedepends=('npm')
optdepends=(
  'npm: for installing and managing npm-based Pi packages'
  'tmux: for background bash capabilities'
  'fd: system-provided backend for the find tool'
  'ripgrep: system-provided backend for the grep tool'
)
options=('!strip' '!debug')
conflicts=('pi')

source=("${url}/releases/download/v${pkgver}/pi-${pkgver}-source.tar.gz")
sha256sums=('74f2987a961c9ae631f22d1d739eecad8f3091da66e6aee44eb96e3c8ce09374')

build() {
  cd "${_pkgname}-${pkgver}"

  npm ci --cache "${srcdir}/npm-cache" --ignore-scripts --no-audit --no-fund

  npm run build:offline

  # Keep only the coding agent and its runtime dependencies
  npm pkg set --json 'workspaces=["packages/{ai,agent,tui,telemetry,coding-agent,codemode,mcp,schema}"]'
  npm prune --omit=dev --ignore-scripts --no-audit --no-fund --cache "${srcdir}/npm-cache"
}

package() {
  cd "${_pkgname}-${pkgver}"

  local mod_dir="/usr/lib/node_modules/$pkgname"

  install -dm755 "$pkgdir/$mod_dir/node_modules" \
                 "$pkgdir/usr/bin" \
                 "$pkgdir/usr/share/doc/$pkgname"

  cp -a node_modules/. "$pkgdir/$mod_dir/node_modules/"

  local _pkg
  for _pkg in ai agent tui telemetry coding-agent codemode mcp schema; do
    install -dm755 "$pkgdir/$mod_dir/packages/$_pkg"
    cp -a "packages/$_pkg/dist" "packages/$_pkg/package.json" "packages/$_pkg/README.md" \
      "$pkgdir/$mod_dir/packages/$_pkg/"
    if [[ -d "packages/$_pkg/node_modules" ]]; then
      cp -a "packages/$_pkg/node_modules" "$pkgdir/$mod_dir/packages/$_pkg/"
    fi
  done

  # Copy the additional files for coding-agent
  cp -a packages/coding-agent/{docs,examples,CHANGELOG.md} \
    "$pkgdir/$mod_dir/packages/coding-agent/"

  ln -s "$mod_dir/packages/coding-agent/dist/bundle/cli.js" "$pkgdir/usr/bin/${pkgname}"

  # Copy coding-agent docs and README and CHANGELOG into /usr/share/doc/pi-coding-agent to align it with Arch packages
  cp -r packages/coding-agent/docs/* packages/coding-agent/examples "$pkgdir/usr/share/doc/$pkgname/"
  install -m644 packages/coding-agent/{README,CHANGELOG}.md "$pkgdir/usr/share/doc/$pkgname/"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
