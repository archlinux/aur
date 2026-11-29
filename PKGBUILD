# Maintainer: Orion-zhen <https://github.com/Orion-zhen>

pkgname=o-pi-remote-worker-git
pkgver=r782.g6c9b5acf
pkgrel=1
pkgdesc="Remote worker for o-pi"
arch=('x86_64')
url='https://github.com/Orion-zhen/o-pi'
license=('AGPL-3.0-only')
depends=('bash' 'git' 'glibc' 'gcc-libs' 'icu')
makedepends=('bun>=1.4.0')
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
  bun install --no-save
}

build() {
  cd "$srcdir/o-pi"
  bun run build:remote-worker
}

package() {
  cd "$srcdir/o-pi"
  install -Dm755 dist/remote-worker/opi-remote-worker "$pkgdir/usr/bin/opi-remote-worker"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
