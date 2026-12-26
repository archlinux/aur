# Maintainer: arqueon <arqueonautis@gmail.com>
pkgname=dux-mail-git
pkgver=r126.edb1e01
pkgrel=8
pkgdesc="Multi-account Linux mail app (Gmail, Graph, IMAP/SMTP) with Go daemon, Quickshell UI, rich composer, and MCP server (git)"
arch=('x86_64' 'aarch64')
url="https://github.com/arqueon/dux-mail"
license=('GPL-3.0-or-later')
depends=('dux-qt-runtime' 'qt6-declarative' 'xdg-utils' 'desktop-file-utils')
makedepends=('go>=2:1.27' 'git')
optdepends=(
  'gnome-keyring: Secret Service storage for tokens and passwords'
  'qt6-webengine: in-app PDF attachment preview with outline and text search'
  'qt6-multimedia: in-app audio and video attachment playback'
  'syntax-highlighting: syntax highlighting for code attachment previews'
  'qt6-imageformats: animated WebP and additional image attachment previews'
  'poppler: pdftotext-based text extraction when copying pages from PDF previews'
  'imagemagick: copy WebP, SVG, and extra image formats to clipboard as PNG'
)
provides=('dux-mail' 'dankmail')
conflicts=('dux-mail' 'dankmail<0.5.1' 'dankmail-git<r999')
replaces=('dankmail-git<r999')
install=dux-mail.install
source=("dux-mail::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd dux-mail
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd dux-mail
  export CGO_ENABLED=0
  export GOFLAGS="-trimpath -mod=readonly -modcacherw"
  make -C core build
}

package() {
  cd dux-mail
  make install PREFIX=/usr DESTDIR="$pkgdir"
  install -Dm644 assets/systemd/dmail.service "$pkgdir/usr/lib/systemd/user/dmail.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 quickshell/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}
