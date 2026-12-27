# Maintainer: FSKY <development@fsky.io>

pkgname=mezzo-bin
pkgver=1.5.3
pkgrel=1
pkgdesc="Privacy-focused front-end for Tenor GIFs (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/fsky/mezzo"
license=('AGPL-3.0-or-later')
depends=('ca-certificates')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
backup=('etc/conf.d/mezzo')

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-amd64::https://gitfield.org/fsky/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-amd64")
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64::https://gitfield.org/fsky/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-arm64")
source=("${pkgname%-bin}-${pkgver}.tar.gz::https://gitfield.org/api/v1/repos/fsky/${pkgname%-bin}/archive/v${pkgver}.tar.gz")

b2sums=('c5b022f96c98cce9c3636b186886349a0dae5294d793e4e8b10befbb33cf9ee79882bf3cc27a0deb1af226360dba88cdf1beb37f2b1c8685b9898c04f8cb5f50')
b2sums_x86_64=('f55264debf650557ace713ba1beb408f4d7e419eb2762c368d17ef0f701d6144531cf752d20f3dc2e8fbb475f8ae431e1b22498f0f9679b8ca04010a91de570f')
b2sums_aarch64=('6e7fec5b780cdee8679db52b19d9a8651bb8f28b17a88226d5fca6a51c0ee7f9974ce6d330b430e353856241aeb1006686cf94f7792916e760b777fe3a936636')

package() {
	cd "$srcdir"
	local _pkg="${pkgname%-bin}"

	# Prebuilt binary
	install -Dm755 "${_pkg}-${pkgver}-linux-"* "$pkgdir/usr/bin/$_pkg"

	# Supporting files from source tarball
	cd "${_pkg}"
	install -Dm644 man/mezzo.1 "$pkgdir/usr/share/man/man1/mezzo.1"
	install -Dm644 man/mezzo-config.5 "$pkgdir/usr/share/man/man5/mezzo-config.5"
	install -Dm644 packaging/systemd/mezzo.service "$pkgdir/usr/lib/systemd/system/mezzo.service"
	install -Dm644 packaging/env/mezzo.confd "$pkgdir/etc/conf.d/mezzo"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkg/README.md"
}
