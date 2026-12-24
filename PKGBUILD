pkgname=trackr
pkgver=0.1.3
pkgrel=1
pkgdesc='Self-hosted Linux and open source news reader with a GTK4 app and AI translation'
arch=('x86_64' 'aarch64')
url='https://github.com/kristyancarvalho/trackr'
license=('GPL-3.0-only')
options=('!debug')
depends=('glibc' 'glib2' 'gtk4' 'libadwaita' 'docker' 'docker-compose' 'docker-buildx' 'make' 'openssl')
makedepends=('go' 'gobject-introspection')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('73b7a472f9ef250d4937636e2aa072e3e5c861372c166f6dbb4d7a1b8d29fbb9')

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
  install -Dm755 packaging/aur/trackr-server "$pkgdir/usr/bin/trackr-server"
  install -Dm644 ui/data/io.github.kristyancarvalho.trackr.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 ui/data/io.github.kristyancarvalho.trackr.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 Makefile compose.yaml -t "$pkgdir/usr/share/trackr"
  install -Dm644 config/trackr.example.toml -t "$pkgdir/usr/share/trackr/config"
  cp -R --no-preserve=ownership backend "$pkgdir/usr/share/trackr/backend"
}
