# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-desec-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="gibdns provider for deSEC DNS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-desec"
license=('0BSD')
depends=('ca-certificates')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz")

b2sums_x86_64=('b84168a210d0879c7b0971d0b00fc57be11b6eeabb79417eebf5b974c6b48107e0016e077ff2cba8950b323b707dac2d68c8b94ba057812749f3417868f24172')
b2sums_aarch64=('584cf0dd20181ef63ebf4ba3b257a6ab88ff080c90cf860935662acc391bc18d1e9dbba99eadf753a42c1b4f4650f8cd2a773b30f9a98eb6260afdd9d767ea82')

package() {
	cd "$srcdir"

	install -Dm755 "${pkgname%-bin}" "$pkgdir/usr/lib/gibdns/${pkgname%-bin}"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/${pkgname%-bin}/README.md"
}
