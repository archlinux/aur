# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=tui-update
pkgver=1.0.0
pkgrel=3
pkgdesc="Terminal UI for pending package updates across pacman, apt, and dnf"
arch=('x86_64')
url="https://github.com/tui-tools/tui-update"
license=('MIT')
groups=('tui-suite')
groups=('tui-suite')
depends=('glibc')
makedepends=('go>=1.27')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('780b51ae5d016c8731286b877ebbc9e9d7488851a727db54d3baa613dccecbaf')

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
