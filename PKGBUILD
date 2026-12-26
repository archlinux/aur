pkgname=trackr
pkgver=0.5.1
pkgrel=1
pkgdesc='Self-hosted GTK4 news reader for the subjects you follow, with AI translation'
arch=('x86_64' 'aarch64')
url='https://github.com/kristyancarvalho/trackr'
license=('GPL-3.0-only')
options=('!debug')
depends=('glibc' 'glib2' 'gtk4' 'libadwaita' 'cairo' 'pango' 'gdk-pixbuf2' 'graphene' 'hicolor-icon-theme')
optdepends=('trackr-server: run the server on this computer')
makedepends=('go' 'gobject-introspection')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('38a9acef541ed21570d375cd43202dcde0af925b892ed830e9dd4edf020706a8')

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
