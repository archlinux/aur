# Maintainer: Xavier Francisco <echo moc.liamg@ocsicnarf.n.reivax | rev>

_npmname=agent-skill-manager
pkgname=asm
pkgver=2.28.0
pkgrel=1
pkgdesc="Universal CLI/TUI for managing AI coding agent skills across 17+ platforms"
arch=('any')
url="https://github.com/luongnv89/asm"
license=('MIT')
depends=('nodejs>=22')
makedepends=('npm')
provides=('agent-skill-manager')
conflicts=('agent-skill-manager')
# Built from the tag: upstream publishes to npm by hand, and its tags run ahead of the registry.
source=("$pkgname-$pkgver.tar.gz::https://github.com/luongnv89/asm/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('27f02bcbea599ae6d0312bda87db5f0c0cda503201450f6addfe1bfb88701f8f')

# Upstream's lockfile pins both trees; npm ci checks every entry's integrity hash.
# --legacy-peer-deps: upstream's .npmrc sets it, and its lockfile was resolved with it.
# --ignore-scripts: no dependency's lifecycle script runs on the builder; upstream's own
# postinstall only warns about other asm binaries on PATH.
_npm_ci() {
  npm ci "$@" --ignore-scripts --legacy-peer-deps --no-audit --no-fund --no-update-notifier \
    --cache "$srcdir/npm-cache"
}

# npm runs in build(), outside fakeroot.
build() {
  cd "$srcdir/$pkgname-$pkgver"
  # The whole tree: the build script needs tsx and esbuild, which are devDependencies.
  _npm_ci
  # scripts/build.ts stamps `git rev-parse --short HEAD` into the CLI. The archive has no
  # .git, so the ceiling keeps it from reading a repository around the build directory.
  GIT_CEILING_DIRECTORIES="$srcdir" npm run build
  node --check dist/agent-skill-manager.js
  # Only the runtime tree ships.
  rm -r node_modules
  _npm_ci --omit=dev
}

package() {
  local _src="$srcdir/$pkgname-$pkgver" _dest="$pkgdir/usr/lib/node_modules/$_npmname"

  # What upstream's package.json lists as `files`, and the runtime tree.
  install -d "$_dest/scripts" "$pkgdir/usr/bin"
  cp -r --no-preserve=ownership "$_src"/{dist,data,node_modules,package.json,README.md} "$_dest/"
  install -m644 "$_src/scripts/postinstall.cjs" "$_dest/scripts/postinstall.cjs"
  chmod 755 "$_dest/dist/agent-skill-manager.js"
  find "$pkgdir/usr/lib/node_modules" -type d -exec chmod 755 {} +

  ln -s "../lib/node_modules/$_npmname/dist/agent-skill-manager.js" "$pkgdir/usr/bin/asm"
  ln -s "../lib/node_modules/$_npmname/dist/agent-skill-manager.js" "$pkgdir/usr/bin/$_npmname"

  install -Dm644 "$_src/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
