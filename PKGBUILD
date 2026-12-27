# Maintainer: FSKY <development@fsky.io>

pkgname=mezzo-git
pkgver=1.5.3
pkgrel=1
pkgdesc="Privacy-focused front-end for Tenor GIFs (git version)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/fsky/mezzo"
license=('AGPL-3.0-or-later')
depends=('glibc' 'ca-certificates')
makedepends=('go' 'git')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
backup=('etc/conf.d/mezzo')
source=("$pkgname::git+https://gitfield.org/fsky/mezzo.git")
b2sums=('SKIP')
options=(!debug)

pkgver() {
	cd "$srcdir/$pkgname"
	git describe --tags --always | sed 's/^v//;s/-/.r/;s/-/./g'
}

build() {
	cd "$srcdir/$pkgname"

	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS} -Wl,-z,relro,-z,now"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

	local _ldflags="-linkmode=external -s -w -X main.version=$pkgver"
	go build -ldflags "$_ldflags" -o "${pkgname%-git}" "./cmd/${pkgname%-git}"
}

package() {
	cd "$srcdir/$pkgname"

	install -Dm755 "${pkgname%-git}" "$pkgdir/usr/bin/${pkgname%-git}"

	install -Dm644 man/mezzo.1 "$pkgdir/usr/share/man/man1/mezzo.1"
	install -Dm644 man/mezzo-config.5 "$pkgdir/usr/share/man/man5/mezzo-config.5"

	install -Dm644 packaging/systemd/mezzo.service "$pkgdir/usr/lib/systemd/system/mezzo.service"
	install -Dm644 packaging/env/mezzo.confd "$pkgdir/etc/conf.d/mezzo"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname%-git}/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/${pkgname%-git}/README.md"
}
