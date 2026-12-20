# Maintainer: David Foucher <dev@tyjak.net>

pkgname=wego
pkgver=3.0
pkgrel=1
pkgdesc='Weather app for the terminal'
url=https://github.com/schachmat/wego
arch=('x86_64')
license=('ISC')
depends=('glibc')
makedepends=('go')
source=("wego-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha512sums=('319f56070311c40442f33ab18da4f13189b18b1c512ee0ca1a15440d8b7de3651c72500f94629bd923639042471b3aa8f07f2b20632c6339a5c0903a2979d0ec')

prepare() {
  cd wego-$pkgver
  export GOPATH="$srcdir/gopath"
  go mod download
}

build() {
  cd wego-$pkgver
  export GOPATH="$srcdir/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o wego .
  ./wego --man > wego.1
}

package() {
  cd wego-$pkgver
  install -Dm755 wego "$pkgdir"/usr/bin/$pkgname
  install -Dm644 wego.1 "$pkgdir"/usr/share/man/man1/$pkgname.1
  install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}

# vim:set ts=2 sw=2 et:
