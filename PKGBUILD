# Maintainer: Hendrikto <hendrik.to@gmail.com>
pkgname=age-plugin-fido2prf
pkgver=0.3.1
pkgrel=2
pkgdesc="age plugin for symmetric encryption with FIDO2 security keys via the PRF extension"
arch=('x86_64')
url="https://github.com/FiloSottile/typage"
license=('BSD-3-Clause')
depends=('glibc' 'libfido2')
makedepends=('go')
source=("typage-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ff197de5e35b526427bd669619a6e052c96d8ac8adb3320632b0de3c62a113ac')

prepare() {
	cd "typage-$pkgver"
	export GOPATH="$srcdir"
	go get -modcacherw filippo.io/age@v1.4.0
	go mod download -modcacherw
}

build() {
	cd "typage-$pkgver"
	export CGO_CPPFLAGS="$CPPFLAGS"
	export CGO_CFLAGS="$CFLAGS"
	export CGO_CXXFLAGS="$CXXFLAGS"
	export CGO_LDFLAGS="$LDFLAGS"
	export GOPATH="$srcdir"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
	go build -o "$pkgname" ./fido2prf/cmd/age-plugin-fido2prf
}

package() {
	cd "typage-$pkgver"
	install -Dm755 "$pkgname" -t "$pkgdir/usr/bin/"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
