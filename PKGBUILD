# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-gcore-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="gibdns provider for Gcore DNS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-gcore"
license=('0BSD')
depends=('ca-certificates')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz")

b2sums_x86_64=('ee3b22f5a2096a96914f43181076ca30d9aff4cfa431867e5499abe1e45d712b0cba183970d9ff6fb360b82e35e2088d62b8e2106b658795701c100877e111cf')
b2sums_aarch64=('dddc76eb68c384749389f624c839ef6fb6e0da4cd16c4f8f58eba23c6a8df130ddbacc5e4cf1c3687fd47d5d8856a2e84e21e0658c7694d7b473ebdf9d3739ba')

package() {
	cd "$srcdir"

	install -Dm755 "${pkgname%-bin}" "$pkgdir/usr/lib/gibdns/${pkgname%-bin}"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/${pkgname%-bin}/README.md"
}
