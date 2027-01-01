# Maintainer: timothason
pkgname=claude-find
pkgver=0.1.2
pkgrel=1
pkgdesc="Every Claude Code and Claude Desktop session on this machine in one searchable window"
arch=('x86_64')
url="https://github.com/timbeach/claude-find"
license=('MIT')
depends=('gtk3' 'sqlite' 'python' 'xclip' 'xdotool' 'xorg-xprop' 'xorg-xwininfo' 'xdg-utils')
optdepends=('claude-code: terminal sessions'
            'claude-desktop-aegix-bin: desktop sessions and projects')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('eb059222856176a5f2bc95d4a953824ffa9c5250180a041ff5a25290b7ee0281')

build() {
  cd "$pkgname-$pkgver"
  make PREFIX=/usr
}

check() {
  cd "$pkgname-$pkgver"
  make test
}

package() {
  cd "$pkgname-$pkgver"
  make install PREFIX=/usr DESTDIR="$pkgdir"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
