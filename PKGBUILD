# Maintainer: FSKY <development@fsky.io>

pkgname=gibcert-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Declarative ACME, local CA, DANE TLSA, and TLS ECH manager (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/fsky/gibcert"
license=('Apache-2.0')
depends=('ca-certificates')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
optdepends=(
	'bind-tools: DNS lookup utilities for verification'
	'openssh: remote certificate deployment over SSH'
	'gibdns-cloudflare: Cloudflare DNS-01 provider'
	'gibdns-desec: deSEC DNS-01 provider'
	'gibdns-gcore: Gcore DNS-01 provider'
	'gibdns-luadns: LuaDNS DNS-01 provider'
)
backup=('etc/gibcert/gibcert.scfg')

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz::https://gitfield.org/fsky/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz::https://gitfield.org/fsky/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz")
source=("${pkgname%-bin}.sysusers"
	"${pkgname%-bin}.tmpfiles")

b2sums=('SKIP' 'SKIP')
b2sums_x86_64=('e325abc706093dba67d72247cd3b9a34103b320ee9806050c4920bfb509dad54defd455ebe8edd9461ecd0f7a3f6082ae2c70a76a7470e4bab5b6da01992aeca')
b2sums_aarch64=('c9e68751e83d638ceddf9a32832ff7ccbc4034e436a7bd7f5947a8d3d356a1bf75dbdb8c0b21e933ec49d051e9dea8f4187c5054e0bf84c53af563e55b7b52d7')

package() {
	cd "$srcdir"
	local _pkg="${pkgname%-bin}"

	install -Dm755 "$_pkg" "$pkgdir/usr/bin/$_pkg"
	install -Dm755 "$_pkg-receive" "$pkgdir/usr/bin/$_pkg-receive"

	install -Dm644 share/man/man1/gibcert.1 "$pkgdir/usr/share/man/man1/gibcert.1"
	install -Dm644 share/man/man1/gibcert-receive.1 "$pkgdir/usr/share/man/man1/gibcert-receive.1"
	install -Dm644 share/man/man5/gibcert.scfg.5 "$pkgdir/usr/share/man/man5/gibcert.scfg.5"

	install -Dm644 "contrib/completions/$_pkg.bash" "$pkgdir/usr/share/bash-completion/completions/$_pkg"
	install -Dm644 "contrib/completions/_$_pkg" "$pkgdir/usr/share/zsh/site-functions/_$_pkg"
	install -Dm644 "contrib/completions/$_pkg.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$_pkg.fish"

	install -Dm644 contrib/systemd/gibcert.service "$pkgdir/usr/lib/systemd/system/gibcert.service"
	install -Dm644 contrib/systemd/gibcert.timer "$pkgdir/usr/lib/systemd/system/gibcert.timer"

	install -Dm644 "etc/$_pkg.scfg" "$pkgdir/etc/$_pkg/$_pkg.scfg"

	install -dm755 "$pkgdir/usr/share/doc/$_pkg/examples"
	install -Dm644 contrib/examples/*.scfg "$pkgdir/usr/share/doc/$_pkg/examples/"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkg/README.md"

	install -Dm644 "$srcdir/$_pkg.sysusers" "$pkgdir/usr/lib/sysusers.d/$_pkg.conf"
	install -Dm644 "$srcdir/$_pkg.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/$_pkg.conf"
}
