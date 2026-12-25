# MAINTAINER: graysky <therealgraysky AT proton DOT me>
pkgname=mcp-auth-proxy
pkgver=2.11.5
pkgrel=1
pkgdesc='OAuth 2.1 authentication proxy for Model Context Protocol (MCP) servers'
arch=('x86_64' 'aarch64')
url='https://github.com/sigbit/mcp-auth-proxy'
license=('MIT')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2e48b03d08c44eded8b753c3a1e090bc0a7c4575631e67bdab9493bcf9a517ec')

prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/go"
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"
  export GOPATH="$srcdir/go"
  export CGO_ENABLED=0
  go build \
    -trimpath \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -o "$pkgname" .
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
