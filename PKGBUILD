# Maintainer: burgernado <burg at burg dot cool>

pkgname=chorus
pkgver=0.7.0
pkgrel=1
pkgdesc="A graphical client to display synced/plain lyrics for the current playing track"
arch=('x86_64')
url="https://github.com/f1nniboy/chorus"
license=('MIT')
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
#  'harfbuzz'
  'libadwaita'
#  'libgirepository'
  'pango'
#  'vulkan-icd-loader'
)
makedepends=(
  'git'
  'go'
)
optdepends=()
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9dd10172b044ba8c85bc4fed8b6f06873c461bd0448c62bd76ba52812dfd0392')

build() {
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o "$pkgname" ./cmd/chorus
}

check() {
  cd "$pkgname-$pkgver"
  desktop-file-validate data/space.f1nn.chorus.desktop
  appstreamcli validate --no-net data/space.f1nn.chorus.metainfo.xml
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 $pkgname "$pkgdir"/usr/bin/$pkgname
  install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 data/space.f1nn.chorus.gschema.xml "$pkgdir/usr/share/glib-2.0/schemas/space.f1nn.chorus.gschema.xml"
  install -Dm644 data/space.f1nn.chorus.desktop "$pkgdir/usr/share/applications/space.f1nn.chorus.desktop"
  install -Dm644 data/space.f1nn.chorus.metainfo.xml "$pkgdir/usr/share/metainfo/space.f1nn.chorus.metainfo.xml"
  install -Dm644 data/icons/hicolor/scalable/apps/space.f1nn.chorus.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/space.f1nn.chorus.svg"
  install -Dm644 data/icons/hicolor/symbolic/apps/space.f1nn.chorus-symbolic.svg "$pkgdir/usr/share/icons/hicolor/symbolic/apps/space.f1nn.chorus-symbolic.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
