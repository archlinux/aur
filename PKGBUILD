# Maintainer: arqueon <arqueonautis@gmail.com>
pkgname=dux-mail
pkgver=0.9.1
pkgrel=1
pkgdesc="Multi-account Linux mail app (Gmail, Graph, IMAP/SMTP) with Go daemon, Quickshell UI, rich composer, and native MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/arqueon/dux-mail"
license=('GPL-3.0-or-later')
depends=('quickshell' 'xdg-utils' 'desktop-file-utils')
makedepends=('go>=2:1.27')
optdepends=(
  'gnome-keyring: Secret Service storage for tokens and passwords'
  'qt6-webengine: in-app PDF attachment preview with outline and text search'
  'qt6-multimedia: in-app audio and video attachment playback'
  'syntax-highlighting: syntax highlighting for code attachment previews'
  'qt6-imageformats: animated WebP and additional image attachment previews'
)
provides=("dankmail=$pkgver")
conflicts=('dankmail<0.5.1')
replaces=('dankmail<0.5.1')
install=dux-mail.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('aa2f8add05b44c778531180a23ff2cda2345120a9eb28f5a3cc2893cd288d3b5')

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
