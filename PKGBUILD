# Maintainer: Andrew Rabert <ar@nullsum.net>

pkgname=rabtap
pkgver=1.46.0
pkgrel=1
pkgdesc="RabbitMQ wire tap and swiss army knife"
arch=('aarch64' 'armv7h' 'i686' 'x86_64')
url="https://github.com/jandelgado/rabtap"
license=('GPL-3.0-only')
depends=('glibc')
makedepends=('git' 'go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('fc9faa6c6b722ab478e6e8f0524966d257c68056ef3b420bb9b561ed1f7643a4')

prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir"
  go mod download -modcacherw
}

build() {
  local _release_commit _release_date
  _release_commit="$(bsdcat "$srcdir/$pkgname-$pkgver.tar.gz" | git get-tar-commit-id)"
  _release_date="$(date -u -d "@$SOURCE_DATE_EPOCH" +%Y-%m-%dT%H:%M:%SZ)"

  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOPATH="$srcdir"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build \
    -ldflags "-linkmode=external
              -compressdwarf=false
              -X 'main.BuildVersion=v$pkgver'
              -X 'main.BuildCommit=$_release_commit'
              -X 'main.BuildDate=$_release_date'
              -X 'main.BuildGoVersion=$(go env GOVERSION)'" \
    -o build/ ./cmd/rabtap
}

check() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir"
  export GOFLAGS="-mod=readonly -modcacherw"
  go test ./cmd/rabtap ./pkg
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 build/rabtap -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
