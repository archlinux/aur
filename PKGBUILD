# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-cloudflare-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="gibdns provider for Cloudflare DNS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-cloudflare"
license=('0BSD')
depends=('ca-certificates')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz")

b2sums_x86_64=('7cfbc036724dc5c6be84259074e8c817fa1f587bc19c2447b760133f516b52d6b582e8e786abe109a07f76a116dac009bae8e51c7ca6b1fe9be720df2d43c2ee')
b2sums_aarch64=('c7e9fc9cd02f55473f853d908a62b01e511974ff1614814302e6a984063c7a759a99581c10fbc3852c50cdc43f2b00f145d4d5b4f4d981d9e46d49635d59edcb')

package() {
	cd "$srcdir"

	install -Dm755 "${pkgname%-bin}" "$pkgdir/usr/lib/gibdns/${pkgname%-bin}"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/${pkgname%-bin}/README.md"
}
