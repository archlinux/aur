# Maintainer: Orion-zhen <https://github.com/Orion-zhen>

pkgname=o-pi-remote-worker-git
pkgver=r783.g7cca5664
pkgrel=1
pkgdesc="Remote worker for o-pi"
arch=('x86_64')
url='https://github.com/Orion-zhen/o-pi'
license=('AGPL-3.0-only')
depends=('bash' 'bun' 'git' 'glibc' 'gcc-libs' 'icu')
optdepends=(
  'o-pi: o-pi TUI'
  'o-pi-web: o-pi WebUI'
  'o-pi-desktop: o-pi Desktop App'
)
provides=('o-pi-remote-worker')
conflicts=('o-pi-remote-worker')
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
  bun run tar:remote-worker --dir
}

package() {
  cd "$srcdir/o-pi"
  install -dm755 "$pkgdir/usr/lib/opi-remote-worker" "$pkgdir/usr/bin"
  cp -a dist/remote-worker/app/. "$pkgdir/usr/lib/opi-remote-worker/"
  cat > "$pkgdir/usr/lib/opi-remote-worker/opi-remote-worker" <<'EOF'
#!/bin/sh
exec /usr/bin/bun --no-env-file --config=/dev/null /usr/lib/opi-remote-worker/main.mjs "$@"
EOF
  ln -s ../lib/opi-remote-worker/opi-remote-worker "$pkgdir/usr/bin/opi-remote-worker"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
