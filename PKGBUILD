# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=tui-users
pkgver=1.0.0
pkgrel=3
pkgdesc="Terminal UI for local accounts, groups, authorized keys, and sudo"
arch=('x86_64')
url="https://github.com/tui-tools/tui-users"
license=('MIT')
groups=('tui-suite')
groups=('tui-suite')
depends=('glibc')
makedepends=('go>=1.27')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7c099add1939348f2b788dd1ca768c343f9d6334aaf707ba5291a4422f895c77')

prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  if [[ -d "./cmd/$pkgname" ]]; then
    go build -ldflags="-s -w -linkmode=external" -o "$pkgname" "./cmd/$pkgname"
  else
    go build -ldflags="-s -w -linkmode=external" -o "$pkgname" .
  fi
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
