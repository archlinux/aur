# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-porkbun-git
pkgver=0.0.0.r1.g53a7a86
pkgrel=1
pkgdesc="gibdns provider for Porkbun DNS (git version)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-porkbun"
license=('0BSD')
depends=('glibc' 'ca-certificates')
makedepends=('go' 'git')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("$pkgname::git+https://gitfield.org/gibdns/gibdns-porkbun.git")
b2sums=('SKIP')
options=(!debug)

pkgver() {
	cd "$srcdir/$pkgname"
	printf '0.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "$srcdir/$pkgname"

	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS} -Wl,-z,relro,-z,now"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

	local _ldflags="-linkmode=external -s -w -X main.version=$pkgver"
	go build -ldflags "$_ldflags" -o "${pkgname%-git}" .
}

package() {
	cd "$srcdir/$pkgname"

	install -Dm755 "${pkgname%-git}" "$pkgdir/usr/lib/gibdns/${pkgname%-git}"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/${pkgname%-git}/README.md"
}
