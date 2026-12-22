# Maintainer: Amin Vakil <info AT aminvakil DOT com>

pkgname=pi-roam
pkgver=1.11.0
pkgrel=1
pkgdesc="Personal Pi AI agent server with a web interface and per-session workers"
arch=('x86_64' 'aarch64')
url="https://github.com/earendil-works/pi"
license=('MIT')
depends=('nodejs' 'pi-env')
makedepends=('npm')
optdepends=(
  'npm: for installing and managing npm-based Pi Roam plugins'
  'git: for installing plugins from Git repositories'
  'openssh: for connecting to remote machines over SSH'
)
options=('!strip' '!debug')

source=("${url}/releases/download/v${pkgver}/pi-${pkgver}-source.tar.gz")
sha256sums=('74f2987a961c9ae631f22d1d739eecad8f3091da66e6aee44eb96e3c8ce09374')

build() {
  cd "pi-${pkgver}"

  export npm_config_cache="${srcdir}/npm-cache"
  npm ci --ignore-scripts --no-audit --no-fund
  npm run build:offline
  npm run build --workspace apps/roam
  npm pack --workspace apps/roam --silent

  # Keep only Roam and its locked runtime dependencies.
  npm ci --workspace apps/roam --omit=dev --ignore-scripts --no-audit --no-fund
}

package() {
  cd "pi-${pkgver}"

  local mod_dir="/usr/lib/node_modules/$pkgname"
  local daemon_dir="$mod_dir/packages/env/bin/pi-env-linux-$(node -p process.arch)"

  install -dm755 "$pkgdir$mod_dir/apps/roam" \
                 "$pkgdir$daemon_dir" \
                 "$pkgdir/usr/bin" \
                 "$pkgdir/usr/share/doc/$pkgname"

  cp -a --parents node_modules/* apps/roam/node_modules packages/*/node_modules/* \
    packages/{ai,chord,codemode,durable,env,mcp,schema,telemetry}/{dist,package.json,README.md} \
    packages/{mcp,schema}/THIRD_PARTY_NOTICES "$pkgdir$mod_dir/"
  bsdtar -xf "earendil-works-${pkgname}-${pkgver}.tgz" -C "$pkgdir$mod_dir/apps/roam" --strip-components=1

  ln -s /usr/bin/pi-env "$pkgdir$daemon_dir/pi-env"
  ln -s "$mod_dir/apps/roam/dist/pi-roam.js" "$pkgdir/usr/bin/pi-roam"

  cp -r apps/roam/{docs,examples} "$pkgdir/usr/share/doc/$pkgname/"
  install -m644 apps/roam/README.md "$pkgdir/usr/share/doc/$pkgname/"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
