# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=tui-ssh
pkgver=1.0.0
pkgrel=3
pkgdesc="Terminal UI for effective sshd_config, live sessions, and host keys"
arch=('x86_64')
url="https://github.com/tui-tools/tui-ssh"
license=('MIT')
groups=('tui-suite')
groups=('tui-suite')
depends=('glibc')
makedepends=('go>=1.27')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('405dcd8e69ed27268dd938e5e96ce6d8cddc81efa857adfe292eb92f0672d672')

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
