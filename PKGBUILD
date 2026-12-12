# Maintainer: Matthew Sexton <matthew@asylumtech.com>

pkgname=tui-tools-launcher
_pkgname=tui-tools
pkgver=0.4.0
pkgrel=2
pkgdesc="Terminal UI launcher and manager for Linux sysadmin TUI utilities"
arch=('x86_64')
url="https://github.com/tui-tools/tui-tools"
license=('MIT')
groups=('tui-suite')
groups=('tui-suite')
depends=('glibc')
makedepends=('go>=1.27')
provides=('tui-tools')
conflicts=('tui-tools')
options=('!strip' '!debug')
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('97cfaf84e8f9f4b788f99757396f2cc6affa2d7062b41f82eacb5532a90131e0')

prepare() {
  cd "$_pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  go mod download -modcacherw
}

build() {
  cd "$_pkgname-$pkgver"
  export GOPATH="$srcdir/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -ldflags="-s -w -linkmode=external" -o "$_pkgname" "./cmd/$_pkgname"
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  ln -s "$_pkgname" "$pkgdir/usr/bin/tui"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
