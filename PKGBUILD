# Maintainer: H3mul <phil.d324@gmail.com>
pkgname=claude-mem-sync
# renovate: datasource=github-releases depName=lopadova/claude-mem-sync
pkgver=1.3.0
pkgrel=2
pkgdesc='Team memory sharing for claude-mem - sync AI memories across developers (wraps @lopadova/claude-mem-sync)'
arch=('x86_64' 'aarch64')
url='https://github.com/lopadova/claude-mem-sync'
license=('MIT')
depends=('nodejs>=18')
conflicts=('claude-mem-sync-git')
makedepends=('npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('91360b9b66dc8c66e80d6a67c8078bcccef8cebd56463aaacd3af8d2b6cc0cc4')

build() {
  cd "$pkgname-$pkgver"
  # dist/ is not committed upstream; the npm package is only on GitHub Packages (auth required)
  npm install --no-fund --no-audit --ignore-scripts --cache "$srcdir/npm-cache"
  npm run build
  npm pack --ignore-scripts --pack-destination "$srcdir"
}

package() {
  npm install -g --no-fund --no-audit --prefix "$pkgdir/usr" \
    --cache "$srcdir/npm-cache" "$srcdir/lopadova-claude-mem-sync-"*.tgz better-sqlite3@13.2.0

  find "$pkgdir/usr" -name package.json -exec sed -i '/"_where"/d' {} +
  chown -R root:root "$pkgdir"

  install -Dm644 "$srcdir/$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"

  test -x "$pkgdir/usr/bin/mem-sync"

  # Upstream's optional better-sqlite3@^11 has no prebuilds and can't compile on Node 26 (npm swallows
  # the failure, leaving an unbuilt copy that shadows ours), so drop it and use the sibling installed
  # above, which ships prebuilds and resolves via lib/node_modules. Check it loads (--help alone never does).
  local lib="$pkgdir/usr/lib/node_modules/@lopadova/claude-mem-sync"
  rm -rf "$lib/node_modules/better-sqlite3"
  (cd "$lib" && node -e "new (require('better-sqlite3'))(':memory:').close()")

  # smoke test: the packaged entrypoint starts and prints help
  "$pkgdir/usr/bin/mem-sync" --help >/dev/null
}
