# Maintainer: Atharv Gokule <gokuleatharv06 at gmail dot com>

pkgname=classroom-session-sync-git
_npmname=classroom-session-sync
_repo=google-classroom-calendar-sync
pkgver=1.0.0.r8.g81d366e
pkgrel=1
pkgdesc="Sync Google Classroom due dates to a local .ics file when your school blocks the Calendar API"
arch=('any')
url="https://github.com/agokule/$_repo"
license=('MIT')
# chromium: launched by path at runtime, which namcap can't see, so it
# warns "may not be needed". bash: Playwright ships bash helper scripts.
depends=('nodejs>=22' 'chromium' 'bash')
makedepends=('git' 'npm')
provides=("$_npmname")
conflicts=("$_npmname")
install="$pkgname.install"
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_repo"
  printf '%s.r%s.g%s' \
    "$(node -p "require('./package.json').version")" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$_repo"
  export npm_config_cache="$srcdir/npm-cache"
  # --ignore-scripts skips the `prepare` script, which would download
  # Playwright's own Chromium into the builder's home. This package uses
  # Arch's chromium instead: with no browser picked and no Playwright
  # download, classroom-sync launches the first Chromium on PATH. No
  # runtime dependency has an install script, so nothing else is lost.
  npm ci --ignore-scripts --no-audit --no-fund
  npm run build
  npm prune --omit=dev --ignore-scripts --no-audit --no-fund
  # prune leaves the dev dependencies' scope dirs (@types, ...) behind, empty.
  find node_modules -mindepth 1 -maxdepth 1 -type d -empty -delete
}

package() {
  cd "$_repo"
  local dest="$pkgdir/usr/lib/node_modules/$_npmname"
  install -d "$dest" "$pkgdir/usr/bin"
  cp -r --no-preserve=ownership package.json dist node_modules "$dest/"
  chmod 755 "$dest/dist/cli.js"
  ln -s "../lib/node_modules/$_npmname/dist/cli.js" "$pkgdir/usr/bin/classroom-sync"

  # User units: each user enables the timer for themselves (see .install).
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user/" \
    systemd/classroom-sync.service systemd/classroom-sync.timer

  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md calendars.example.json
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
}
