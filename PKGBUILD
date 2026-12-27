# Maintainer: David Foucher <dev@tyjak.net>

pkgname=wego
pkgver=3.1
pkgrel=1
pkgdesc='Weather app for the terminal'
url=https://github.com/schachmat/wego
arch=('x86_64')
license=('ISC')
depends=('glibc')
makedepends=('go')
source=("wego-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha512sums=('21f6887462232f0f45ba94e5071f8216dc6ca25d07532104fefaa4401759ced92e9ed17275f80120e4de53a1d149160057450e2681b782ca9ca4a4a26d178f47')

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
