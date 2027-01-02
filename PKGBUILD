# Maintainer: David Foucher <dev@tyjak.net>

pkgname=wego
pkgver=3.1.1
pkgrel=1
pkgdesc='Weather app for the terminal'
url=https://github.com/schachmat/wego
arch=('x86_64')
license=('ISC')
depends=('glibc')
makedepends=('go')
source=("wego-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha512sums=('c4add1f4ae028470c1f0a3aaca4b0f7717f4da25f7727c134a9a29336ec6a30134922a537c9c403dd3db351d565b69e713fc1f42869d39b69f0c6d1be3853b46')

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
