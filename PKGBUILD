# Maintainer: Sergius <sergius AT sarbs DOT xyz>

_gitname=dwmblocks-async
pkgname=sarbs-dwmblocks-async-git
pkgver=2026.12.02.r85.g22a3ea1
pkgrel=1
pkgdesc="Asynchrone, modulare Statusbar für dwm (Teil von SARBS)"
arch=('x86_64')
url="https://codeberg.org/Sergius/dwmblocks-async"
license=('GPL-2.0-or-later')
depends=('libxcb' 'xcb-util')
makedepends=('git' 'pkgconf')
provides=('dwmblocks-async')
conflicts=('dwmblocks-async')
source=("git+$url")
sha256sums=('SKIP')
options=(!debug)

pkgver() {
  cd "$_gitname"
  printf "%s.r%s.g%s" "$(git log -1 --format=%cd --date=format:'%Y.%m.%d')" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$_gitname"
  make PREFIX=/usr
}

package() {
  cd "$_gitname"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
