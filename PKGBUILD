# Maintainer: timothason
pkgname=claude-find
pkgver=0.1.1
pkgrel=1
pkgdesc="Every Claude Code and Claude Desktop session on this machine in one searchable window"
arch=('x86_64')
url="https://github.com/timbeach/claude-find"
license=('MIT')
depends=('gtk3' 'sqlite' 'python' 'xclip' 'xdotool' 'xorg-xprop' 'xorg-xwininfo' 'xdg-utils')
optdepends=('claude-code: terminal sessions'
            'claude-desktop-aegix-bin: desktop sessions and projects')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('64b7816957b256255123d7b480b0142f51cc5999f752ac72992738ff51cfa8e2')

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
