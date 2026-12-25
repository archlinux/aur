# Maintainer: arqueon <arqueonautis@gmail.com>
pkgname=dux-mail
pkgver=0.10.0
pkgrel=1
pkgdesc="Multi-account Linux mail app (Gmail, Graph, IMAP/SMTP) with Go daemon, Quickshell UI, rich composer, and native MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/arqueon/dux-mail"
license=('GPL-3.0-or-later')
depends=('dux-qt-runtime' 'qt6-declarative' 'xdg-utils' 'desktop-file-utils')
makedepends=('go>=2:1.27')
optdepends=(
  'gnome-keyring: Secret Service storage for tokens and passwords'
  'qt6-webengine: in-app PDF attachment preview with outline and text search'
  'qt6-multimedia: in-app audio and video attachment playback'
  'syntax-highlighting: syntax highlighting for code attachment previews'
  'qt6-imageformats: animated WebP and additional image attachment previews'
  'poppler: copy current-page or full-document text from PDF previews'
  'imagemagick: copy WebP, SVG, and extra image formats to clipboard as PNG'
)
provides=("dankmail=$pkgver")
conflicts=('dankmail<0.5.1')
replaces=('dankmail<0.5.1')
install=dux-mail.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8fbf14df078de58c11962f2e2eddc91d5da867dc5cdfbcdd971662d15a7da76d')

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
