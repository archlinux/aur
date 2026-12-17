# Maintainer: vel <vel@riseup.net>

pkgname=gibcert
pkgver=0.3.0
pkgrel=3
pkgdesc="Declarative ACME, local CA, DANE TLSA, and TLS ECH manager."
arch=('x86_64')
url="https://gitfield.org/fsky/gibcert"
license=('Apache-2.0')
makedepends=('go')
# Sadly https://gitfield.org/fsky/gibcert/archive/v$pkgver.tar.gz does not work (request is blocked)
_commit="c9c4d0e4918c76f55758ae912ab209ae3d4627f1"
source=("$pkgname-$pkgver.tar.gz::https://gitfield.org/api/v1/repos/fsky/gibcert/archive/$_commit.tar.gz?rev=$_commit")
b2sums=('64681614e864281fb8e826b328756075906e9875a6dbbb87ad07b6fccd2ae9bc8c7c0eb62be17874a61c6a7aa4dfbab988bec7285d8c3891c92d50b4747ab95c')
options=(!debug)

build() {
	cd "$srcdir/$pkgname"

	local _module _date _ldflags
	_module=$(go list -m)
	_date=$(date -u +%Y-%m-%dT%H:%M:%SZ)
	_ldflags="-s -w -X ${_module}/internal/buildinfo.Version=${pkgver} -X ${_module}/internal/buildinfo.Commit=${_commit} -X ${_module}/internal/buildinfo.Date=${_date} -X ${_module}/internal/buildinfo.BuiltBy=makepkg"

	local -a _buildflags=(-trimpath -ldflags "$_ldflags")

	go build "${_buildflags[@]}" -o "$pkgname" "./cmd/$pkgname"
	go build "${_buildflags[@]}" -o "$pkgname-receive" "./cmd/$pkgname-receive"

	./$pkgname completion bash > contrib/completions/$pkgname.bash
	./$pkgname completion zsh  > contrib/completions/_$pkgname
	./$pkgname completion fish > contrib/completions/$pkgname.fish
}

package() {
	cd "$srcdir/$pkgname"

	install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
	install -Dm755 "$pkgname-receive" "$pkgdir/usr/bin/$pkgname-receive"

	install -dm755 "$pkgdir/usr/share/doc/$pkgname/examples"
	install -Dm644 contrib/examples/* "$pkgdir/usr/share/doc/$pkgname/examples/"

	install -dm755 "$pkgdir/usr/lib/systemd/system"
	install -Dm644 contrib/systemd/* "$pkgdir/usr/lib/systemd/system/"

	install -dm755 "$pkgdir/etc/$pkgname"
	install -dm755 "$pkgdir/etc/$pkgname/conf.d"
	install -Dm644 "etc/$pkgname.scfg" "$pkgdir/etc/$pkgname/$pkgname.scfg"

	install -Dm644 NOTICE "$pkgdir/usr/share/doc/$pkgname/NOTICE"
	install -Dm644 LICENSE "$pkgdir/usr/share/doc/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

	install -Dm644 -t "$pkgdir/usr/share/man/man1/" docs/man/*.1
	install -Dm644 -t "$pkgdir/usr/share/man/man5/" docs/man/*.5

	install -Dm644 "contrib/completions/$pkgname.bash" "$pkgdir/usr/share/bash-completion/completions/$pkgname"
	install -Dm644 "contrib/completions/_$pkgname" "$pkgdir/usr/share/zsh/site-functions/_$pkgname"
	install -Dm644 "contrib/completions/$pkgname.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$pkgname.fish"
}
