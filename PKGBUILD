pkgname=trackr
pkgver=0.3.0
pkgrel=1
pkgdesc='GTK4 reader for Linux and open source news, with AI translation and summaries'
arch=('x86_64' 'aarch64')
url='https://github.com/kristyancarvalho/trackr'
license=('GPL-3.0-only')
options=('!debug')
depends=('glibc' 'glib2' 'gtk4' 'libadwaita' 'cairo' 'pango' 'gdk-pixbuf2' 'graphene' 'hicolor-icon-theme')
optdepends=('trackr-server: run the server on this computer')
makedepends=('go' 'gobject-introspection')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e3a8ca06fa412844c4150a63fa710b6519729e81487341d7a41e33b25bfca84e')

build() {
  cd "$pkgname-$pkgver/ui"
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -modcacherw'
  go build -ldflags='-linkmode=external' -o trackr ./cmd/trackr
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 ui/trackr "$pkgdir/usr/bin/trackr"
  install -Dm644 ui/data/io.github.kristyancarvalho.trackr.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 ui/data/io.github.kristyancarvalho.trackr.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
