# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=tui-wireguard
pkgver=0.6.3
pkgrel=3
pkgdesc="Terminal UI for managing WireGuard interfaces and peers"
arch=('x86_64')
url="https://github.com/tui-tools/tui-wireguard"
license=('MIT')
groups=('tui-suite')
groups=('tui-suite')
depends=('glibc')
makedepends=('go>=1.27')
optdepends=(
  'wireguard-tools: WireGuard management backend'
)
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('de8fa02f73ea3abfd61e26812cb22c84b820c2758c6e0558406dec8ce5bab765')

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
