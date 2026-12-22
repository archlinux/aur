# Maintainer: sphekes <sphekes@qq.com>

pkgname=voyager-cli-git
_pkgname=voyager-cli
pkgver=0.5.2.r75.gc82ea79
pkgrel=1
pkgdesc='Drive ChatGPT and Google AI sites via the Voyager browser extension (git)'
arch=('any')
url='https://github.com/voyager-crew/voyager-cli'
license=('MIT')
depends=('nodejs>=20.3')
makedepends=('bun' 'git')
optdepends=('rclone: upload attachments with --drive')
# aur/voyager and aur/voyager-bin (Lemmy/PieFed client) also install /usr/bin/voyager.
provides=("$_pkgname")
conflicts=("$_pkgname" 'voyager')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' \
    "$(node -p "require('./package.json').version")" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  BUN_INSTALL_CACHE_DIR="$srcdir/bun-cache" bun install --frozen-lockfile --ignore-scripts
}

build() {
  cd "$_pkgname"
  bun run build
}

check() {
  cd "$_pkgname"
  local version expected
  expected="$(node -p "require('./package.json').version")"
  version="$(VOYAGER_HOME="$srcdir/check-home" node dist/cli.mjs --version)"
  [[ "$version" == "$expected" ]]
  VOYAGER_HOME="$srcdir/check-home" node dist/cli.mjs --help >/dev/null
}

package() {
  cd "$_pkgname"

  install -Dm755 dist/cli.mjs "$pkgdir/usr/lib/$_pkgname/cli.mjs"
  install -dm755 "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/cli.mjs" "$pkgdir/usr/bin/voyager"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md README_ZH.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 skills/voyager/*.md -t "$pkgdir/usr/share/doc/$pkgname/skills/voyager"
}
