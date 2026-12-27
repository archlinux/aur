# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-luadns
pkgver=0.4.0
pkgrel=2
pkgdesc="gibdns provider for LuaDNS"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-luadns"
license=('0BSD')
depends=('glibc' 'ca-certificates')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://gitfield.org/api/v1/repos/gibdns/$pkgname/archive/v$pkgver.tar.gz")
b2sums=('13e328acf3ab3f3825cc130872ff1711dab7f56e29d1d21978eefa06278a44416a56bab4c8728c862e1fc12f824baa1cfc00edc53c963d14fe696b47b4150496')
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
