# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-desec
pkgver=0.4.0
pkgrel=2
pkgdesc="gibdns provider for deSEC DNS"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-desec"
license=('0BSD')
depends=('glibc' 'ca-certificates')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://gitfield.org/api/v1/repos/gibdns/$pkgname/archive/v$pkgver.tar.gz")
b2sums=('a4112439537dbc394771212b778ba5c7c64a9f5abcb45b92691824e91e76f4fb3141979744f4e3e8e9c01ccfc92d346ad3ae2348ccc909c1c4881fcce62e0d49')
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
