# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=tui-cron
pkgver=1.0.0
pkgrel=3
pkgdesc="Terminal UI for systemd timers and cron jobs"
arch=('x86_64')
url="https://github.com/tui-tools/tui-cron"
license=('MIT')
groups=('tui-suite')
groups=('tui-suite')
depends=('glibc')
makedepends=('go>=1.27')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f2c140dc163fc94a82c7bfa01da3b069993d7957f12e5169e2c680404964b36e')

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
