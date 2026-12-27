# Maintainer: FSKY <development@fsky.io>

pkgname=mezzo
pkgver=1.5.3
pkgrel=2
pkgdesc="Privacy-focused front-end for Tenor GIFs"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/fsky/mezzo"
license=('AGPL-3.0-or-later')
depends=('glibc' 'ca-certificates')
makedepends=('go')
backup=('etc/conf.d/mezzo')
source=("$pkgname-$pkgver.tar.gz::https://gitfield.org/api/v1/repos/fsky/$pkgname/archive/v$pkgver.tar.gz")
b2sums=('c5b022f96c98cce9c3636b186886349a0dae5294d793e4e8b10befbb33cf9ee79882bf3cc27a0deb1af226360dba88cdf1beb37f2b1c8685b9898c04f8cb5f50')
options=(!debug)

build() {
	cd "$srcdir/$pkgname"

	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS} -Wl,-z,relro,-z,now"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

	local _ldflags="-linkmode=external -s -w -X main.version=$pkgver"
	go build -ldflags "$_ldflags" -o "$pkgname" "./cmd/$pkgname"
}

package() {
	cd "$srcdir/$pkgname"

	install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"

	install -Dm644 man/mezzo.1 "$pkgdir/usr/share/man/man1/mezzo.1"
	install -Dm644 man/mezzo-config.5 "$pkgdir/usr/share/man/man5/mezzo-config.5"

	install -Dm644 packaging/systemd/mezzo.service "$pkgdir/usr/lib/systemd/system/mezzo.service"
	install -Dm644 packaging/env/mezzo.confd "$pkgdir/etc/conf.d/mezzo"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
