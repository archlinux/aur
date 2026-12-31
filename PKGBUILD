# Maintainer: Timothy D Beach <beachtimothyd@gmail.com>
pkgname=remember
pkgver=0.3.3
pkgrel=1
pkgdesc="One key for every thought: notes, and reminders that stay until you deal with them"
arch=('x86_64')
url="https://github.com/timbeach/remember"
license=('MIT')
options=(!lto)
depends=('gtk3' 'cron' 'libnotify' 'procps-ng' 'util-linux')
makedepends=('cargo')
optdepends=('notification-daemon: show the short messages'
            'jq: the Board button for an Obsidian board'
            'xdotool: the Board button with the Obsidian Kanban plugin'
            'libpulse: keep spoken reminders quiet during calls')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e1ed92bcc198dfbd47a5550d11e6f747c6d83a7f593fa01d2801f297ff3f1bb6')

build() {
  cd "$pkgname-$pkgver"
  make
}

check() {
  cd "$pkgname-$pkgver"
  make test
}

package() {
  cd "$pkgname-$pkgver"
  make install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
