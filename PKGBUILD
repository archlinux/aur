# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-cloudflare
pkgver=0.4.0
pkgrel=2
pkgdesc="gibdns provider for Cloudflare DNS"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-cloudflare"
license=('0BSD')
depends=('glibc' 'ca-certificates')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://gitfield.org/api/v1/repos/gibdns/$pkgname/archive/v$pkgver.tar.gz")
b2sums=('f1884a8024d91f22a910061ff07e0d0e00253985bd0cc1b643b3d4bc8d3be0dd87e3c80e4b229deb1530cf925f9b4af8720d9639069b64bcf8027b08d45402b5')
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
