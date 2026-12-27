# Maintainer: FSKY <development@fsky.io>

pkgname=gibcert
pkgver=0.3.0
pkgrel=4
pkgdesc="Declarative ACME, local CA, DANE TLSA, and TLS ECH manager"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/fsky/gibcert"
license=('Apache-2.0')
depends=('glibc' 'ca-certificates')
makedepends=('go')
optdepends=(
	'bind-tools: DNS lookup utilities for verification'
	'openssh: remote certificate deployment over SSH'
	'gibdns-cloudflare: Cloudflare DNS-01 provider'
	'gibdns-desec: deSEC DNS-01 provider'
	'gibdns-gcore: Gcore DNS-01 provider'
	'gibdns-luadns: LuaDNS DNS-01 provider'
)
backup=('etc/gibcert/gibcert.scfg')
source=("$pkgname-$pkgver.tar.gz::https://gitfield.org/api/v1/repos/fsky/$pkgname/archive/v$pkgver.tar.gz"
	"$pkgname.sysusers"
	"$pkgname.tmpfiles")
b2sums=('64681614e864281fb8e826b328756075906e9875a6dbbb87ad07b6fccd2ae9bc8c7c0eb62be17874a61c6a7aa4dfbab988bec7285d8c3891c92d50b4747ab95c'
	'SKIP'
	'SKIP')
options=(!debug)

build() {
	cd "$srcdir/$pkgname"

	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS} -Wl,-z,relro,-z,now"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

	local _module _date _ldflags
	_module=$(go list -m)
	_date=$(date -u +%Y-%m-%dT%H:%M:%SZ)
	_ldflags="-linkmode=external -s -w -X ${_module}/internal/buildinfo.Version=${pkgver} -X ${_module}/internal/buildinfo.Commit=release -X ${_module}/internal/buildinfo.Date=${_date} -X ${_module}/internal/buildinfo.BuiltBy=makepkg"

	go build -ldflags "$_ldflags" -o "$pkgname" "./cmd/$pkgname"
	go build -ldflags "$_ldflags" -o "$pkgname-receive" "./cmd/$pkgname-receive"

	./$pkgname completion bash > "contrib/completions/$pkgname.bash"
	./$pkgname completion zsh  > "contrib/completions/_$pkgname"
	./$pkgname completion fish > "contrib/completions/$pkgname.fish"
}

package() {
	cd "$srcdir/$pkgname"

	# Binaries
	install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
	install -Dm755 "$pkgname-receive" "$pkgdir/usr/bin/$pkgname-receive"

	# Man pages
	install -Dm644 docs/man/gibcert.1 "$pkgdir/usr/share/man/man1/gibcert.1"
	install -Dm644 docs/man/gibcert-receive.1 "$pkgdir/usr/share/man/man1/gibcert-receive.1"
	install -Dm644 docs/man/gibcert.scfg.5 "$pkgdir/usr/share/man/man5/gibcert.scfg.5"

	# Shell completions
	install -Dm644 "contrib/completions/$pkgname.bash" "$pkgdir/usr/share/bash-completion/completions/$pkgname"
	install -Dm644 "contrib/completions/_$pkgname" "$pkgdir/usr/share/zsh/site-functions/_$pkgname"
	install -Dm644 "contrib/completions/$pkgname.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$pkgname.fish"

	# Systemd service and timer
	install -Dm644 contrib/systemd/gibcert.service "$pkgdir/usr/lib/systemd/system/gibcert.service"
	install -Dm644 contrib/systemd/gibcert.timer "$pkgdir/usr/lib/systemd/system/gibcert.timer"

	# Configuration
	install -Dm644 "etc/$pkgname.scfg" "$pkgdir/etc/$pkgname/$pkgname.scfg"

	# Examples
	install -dm755 "$pkgdir/usr/share/doc/$pkgname/examples"
	install -Dm644 contrib/examples/*.scfg "$pkgdir/usr/share/doc/$pkgname/examples/"

	# License and docs
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

	# Sysusers and tmpfiles for state/cache directories
	install -Dm644 "$srcdir/$pkgname.sysusers" "$pkgdir/usr/lib/sysusers.d/$pkgname.conf"
	install -Dm644 "$srcdir/$pkgname.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"
}
