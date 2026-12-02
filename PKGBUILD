# Maintainer: arqueon <arqueonautis@gmail.com>
pkgname=dux-mail
pkgver=0.7.3
pkgrel=1
pkgdesc="Multi-account Linux mail app (Gmail, Graph, IMAP/SMTP) with Go daemon, Quickshell UI, rich composer, and native MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/arqueon/dux-mail"
license=('GPL-3.0-or-later')
depends=('quickshell' 'xdg-utils' 'desktop-file-utils')
makedepends=('go')
optdepends=('gnome-keyring: Secret Service storage for tokens and passwords')
provides=("dankmail=$pkgver")
conflicts=('dankmail<0.5.1')
replaces=('dankmail<0.5.1')
install=dux-mail.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e4512f8b6646db9ee6eee0a984ce9ee1bc80890a2dc75d450cd309c47c1cf6f4')

build() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  # Release archives have no Git metadata; version information is supplied below.
  export GOFLAGS="-trimpath -mod=readonly -modcacherw -buildvcs=false"
  make -C core build VERSION="v$pkgver" COMMIT="release"
}

package() {
  cd "$pkgname-$pkgver"
  make install PREFIX=/usr DESTDIR="$pkgdir"
  install -Dm644 assets/systemd/dmail.service "$pkgdir/usr/lib/systemd/user/dmail.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 quickshell/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
