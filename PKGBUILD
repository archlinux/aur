# Maintainer: D7OM <hello@d7om.dev>
pkgname=stashd
pkgver=0.1.0
pkgrel=2
pkgdesc="Fast native clipboard manager with a popup at the cursor (formerly clipse-gui)"
arch=('x86_64' 'aarch64')
url="https://github.com/d7omdev/stashd"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'layer-shell-qt' 'wl-clipboard' 'libx11' 'libxfixes' 'hicolor-icon-theme')
optdepends=('ttf-inter: the interface font'
            'wtype: paste into the app on Wayland'
            'xdotool: paste into the app on X11'
            'xclip: copy on X11'
            'ttf-jetbrains-mono: monospace font for code and paths'
            'noto-fonts: Arabic font')
makedepends=('go' 'git' 'just')
options=('!debug')
provides=('clipse-gui')
conflicts=('clipse-gui')
replaces=('clipse-gui')
install=stashd.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('11356227043e5805981257eeebcadbaa840aa8dc0744fbe5a58aeea798c698ad')

prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  export CGO_CPPFLAGS="$CPPFLAGS" CGO_CFLAGS="$CFLAGS" CGO_CXXFLAGS="$CXXFLAGS" CGO_LDFLAGS="$LDFLAGS"
  just build "$pkgver"
}

check() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  go test ./internal/...
}

package() {
  cd "$pkgname-$pkgver"
  just install "$pkgdir" /usr
}
