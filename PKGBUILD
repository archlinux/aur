# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-gcore
pkgver=0.4.0
pkgrel=2
pkgdesc="gibdns provider for Gcore DNS"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-gcore"
license=('0BSD')
depends=('glibc' 'ca-certificates')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://gitfield.org/api/v1/repos/gibdns/$pkgname/archive/v$pkgver.tar.gz")
b2sums=('98a840838ef258127fec7d09b15a4b10aec35c011d099702810bb3fd660dbf63437230b085f1e05e50ff87827d3e8d30892b3b83055d5b1e469743d41d846780')
options=(!debug)

build() {
	cd "$srcdir/$pkgname"

	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS} -Wl,-z,relro,-z,now"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

	local _ldflags="-linkmode=external -s -w -X main.version=$pkgver"
	go build -ldflags "$_ldflags" -o "$pkgname" .
}

package() {
	cd "$srcdir/$pkgname"

	install -Dm755 "$pkgname" "$pkgdir/usr/lib/gibdns/$pkgname"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
