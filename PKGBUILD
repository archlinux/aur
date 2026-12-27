# Maintainer: FSKY <development@fsky.io>

pkgname=gibcert-git
pkgver=0.3.0.r9.g0610077
pkgrel=1
pkgdesc="Declarative ACME, local CA, DANE TLSA, and TLS ECH manager (git version)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/fsky/gibcert"
license=('Apache-2.0')
depends=('glibc' 'ca-certificates')
makedepends=('go' 'git')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
optdepends=(
	'bind-tools: DNS lookup utilities for verification'
	'openssh: remote certificate deployment over SSH'
	'gibdns-cloudflare: Cloudflare DNS-01 provider'
	'gibdns-desec: deSEC DNS-01 provider'
	'gibdns-gcore: Gcore DNS-01 provider'
	'gibdns-luadns: LuaDNS DNS-01 provider'
)
backup=('etc/gibcert/gibcert.scfg')
source=("$pkgname::git+https://gitfield.org/fsky/gibcert.git"
	"${pkgname%-git}.sysusers"
	"${pkgname%-git}.tmpfiles")
b2sums=('SKIP'
	'SKIP'
	'SKIP')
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

	local _pkg="${pkgname%-git}"
	local _module _date _ldflags
	_module=$(go list -m)
	_date=$(date -u +%Y-%m-%dT%H:%M:%SZ)
	_ldflags="-linkmode=external -s -w -X ${_module}/internal/buildinfo.Version=${pkgver} -X ${_module}/internal/buildinfo.Commit=$(git rev-parse --short HEAD) -X ${_module}/internal/buildinfo.Date=${_date} -X ${_module}/internal/buildinfo.BuiltBy=makepkg"

	go build -ldflags "$_ldflags" -o "$_pkg" "./cmd/$_pkg"
	go build -ldflags "$_ldflags" -o "$_pkg-receive" "./cmd/$_pkg-receive"

	./$_pkg completion bash > "contrib/completions/$_pkg.bash"
	./$_pkg completion zsh  > "contrib/completions/_$_pkg"
	./$_pkg completion fish > "contrib/completions/$_pkg.fish"
}

package() {
	cd "$srcdir/$pkgname"
	local _pkg="${pkgname%-git}"

	install -Dm755 "$_pkg" "$pkgdir/usr/bin/$_pkg"
	install -Dm755 "$_pkg-receive" "$pkgdir/usr/bin/$_pkg-receive"

	install -Dm644 docs/man/gibcert.1 "$pkgdir/usr/share/man/man1/gibcert.1"
	install -Dm644 docs/man/gibcert-receive.1 "$pkgdir/usr/share/man/man1/gibcert-receive.1"
	install -Dm644 docs/man/gibcert.scfg.5 "$pkgdir/usr/share/man/man5/gibcert.scfg.5"

	install -Dm644 "contrib/completions/$_pkg.bash" "$pkgdir/usr/share/bash-completion/completions/$_pkg"
	install -Dm644 "contrib/completions/_$_pkg" "$pkgdir/usr/share/zsh/site-functions/_$_pkg"
	install -Dm644 "contrib/completions/$_pkg.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$_pkg.fish"

	install -Dm644 contrib/systemd/gibcert.service "$pkgdir/usr/lib/systemd/system/gibcert.service"
	install -Dm644 contrib/systemd/gibcert.timer "$pkgdir/usr/lib/systemd/system/gibcert.timer"

	install -Dm644 "etc/$_pkg.scfg" "$pkgdir/etc/$_pkg/$_pkg.scfg"

	install -dm755 "$pkgdir/usr/share/doc/$_pkg/examples"
	install -Dm644 contrib/examples/*.scfg "$pkgdir/usr/share/doc/$_pkg/examples/"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_pkg/LICENSE"
	install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$_pkg/NOTICE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkg/README.md"

	install -Dm644 "$srcdir/$_pkg.sysusers" "$pkgdir/usr/lib/sysusers.d/$_pkg.conf"
	install -Dm644 "$srcdir/$_pkg.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/$_pkg.conf"
}
