pkgname=trackr
pkgver=0.2.0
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
sha256sums=('cd2a759713a46d98e17441a6ab2bf8cd823f71a5c27979dc28667095a6a099f8')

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
