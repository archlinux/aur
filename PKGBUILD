# Run updpkgsums after the release tag exists: the checksum below is a placeholder.
pkgname=musicorderer
pkgver=1.1.0
pkgrel=1
pkgdesc='Rename music files to match official track listings from MusicBrainz'
arch=('x86_64' 'aarch64')
url='https://github.com/decbr/MusicOrderer'
license=('GPL-3.0-only')
depends=('glibc')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6ebf22a160ae27d9110ec3a75a39dbf7f222e3e6dd5a68e8d84ca82fd585c5d3')

build() {
  cd "MusicOrderer-$pkgver"
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw'
  mkdir -p build
  go build -o build/ ./cmd/musicorderer ./cmd/mbfind
}

check() {
  cd "MusicOrderer-$pkgver"
  go test ./...
}

package() {
  cd "MusicOrderer-$pkgver"
  install -Dm755 -t "$pkgdir/usr/bin" build/musicorderer build/mbfind
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
}
