# Maintainer: Orion-zhen <https://github.com/Orion-zhen>

pkgname=o-pi-web-git
pkgver=r783.g7cca5664
pkgrel=1
pkgdesc="Orion's Pi Agent with custom tools and enhancements (WebUI version)"
arch=('x86_64')
url='https://github.com/Orion-zhen/o-pi'
license=('AGPL-3.0-only')
depends=('bash' 'bun' 'git' 'glibc' 'gcc-libs' 'icu')
optdepends=('libnotify: desktop notifications')
provides=('o-pi-web')
conflicts=('o-pi-web')
options=('!strip' '!debug')
source=("o-pi::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/o-pi"
  printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/o-pi"
  ELECTRON_SKIP_BINARY_DOWNLOAD=1 bun install --no-save
}

build() {
  cd "$srcdir/o-pi"
  bun run tar:web --dir
}

package() {
  cd "$srcdir/o-pi"
  install -dm755 "$pkgdir/usr/lib/opi-web" "$pkgdir/usr/bin"
  cp -a dist/web/app/. "$pkgdir/usr/lib/opi-web/"
  cat > "$pkgdir/usr/lib/opi-web/opi-web" <<'EOF'
#!/bin/sh
exec /usr/bin/bun --no-env-file --config=/dev/null /usr/lib/opi-web/main.mjs "$@"
EOF
  ln -s ../lib/opi-web/opi-web "$pkgdir/usr/bin/opi-web"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
