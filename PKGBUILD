# Maintainer: Timothy D Beach <beachtimothyd@gmail.com>
pkgname=remember
pkgver=0.4.0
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
sha256sums=('0a435b215d71371172fb716df41b2e949f301a4f9603c338e39ad19aea6d5559')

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
