# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

# CI updates pkgver and the checksums when upstream releases (see .github/workflows/release-packages.yml).

pkgname=fix-storage
pkgver=0.1.0
pkgrel=1
pkgdesc='See what is filling your disk, find the culprit, and clear what is safe to clear, from the terminal'
arch=(x86_64 aarch64)
url='https://github.com/govijr/fix-storage'
license=(MIT)
# nodejs runs the CLI; the rest are the system libraries the bundled pixel/Electron graphics runtime links
# against for the interactive view (mirrors the namcap report for the packaged files).
depends=(
  alsa-lib
  at-spi2-core
  cairo
  dbus
  expat
  glib2
  gtk3
  libcups
  libx11
  libxcb
  libxcomposite
  libxdamage
  libxext
  libxfixes
  libxkbcommon
  libxrandr
  mesa
  nodejs
  nspr
  nss
  pango
  systemd-libs
)
makedepends=(npm unzip)
options=(!strip !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('95533d9c08d3e2c92b5069f7261c2aef0e3d373e2778213bb5d240e19ae5a7e6')

prepare() {
  cd "$pkgname-$pkgver"
  # v0.1.0 stamps "os": ["darwin"]; upstream main already targets Linux too, so relax the gate until a release
  # carries it. Without this, npm refuses to install on Linux (EBADPLATFORM).
  node -e "const fs = require('fs');
    const j = JSON.parse(fs.readFileSync('package.json'));
    j.os = ['darwin', 'linux'];
    fs.writeFileSync('package.json', JSON.stringify(j, null, 2) + '\n')"
}

build() {
  cd "$pkgname-$pkgver"
  export npm_config_cache="$srcdir/npm-cache"
  # The pixel postinstall unpacks the graphics runtime in $TMPDIR and moves it into place, which fails with EXDEV
  # when /tmp is a separate filesystem (tmpfs). Keep it on the same filesystem, as upstream's install.sh does.
  mkdir -p "$srcdir/tmp"
  export TMPDIR="$srcdir/tmp"
  npm ci --cache "$srcdir/npm-cache"
  npm run build
}

check() {
  cd "$pkgname-$pkgver"
  export npm_config_cache="$srcdir/npm-cache"
  npm run typecheck
  node bin/fix-storage.cjs --help
  node bin/fix-storage.cjs --demo --plain > /dev/null
  node bin/fix-storage.cjs --demo --json | node -e 'JSON.parse(require("fs").readFileSync(0, "utf8"))'
}

package() {
  cd "$pkgname-$pkgver"
  export npm_config_cache="$srcdir/npm-cache"
  npm prune --omit=dev --cache "$srcdir/npm-cache"

  install -d "$pkgdir/usr/lib/$pkgname"
  cp -a bin dist node_modules package.json "$pkgdir/usr/lib/$pkgname/"
  # npm prune empties @types/ but leaves the directory behind.
  find "$pkgdir/usr/lib/$pkgname/node_modules" -type d -empty -delete

  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/bin/fix-storage.cjs" "$pkgdir/usr/bin/$pkgname"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
