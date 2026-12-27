# Maintainer: FSKY <development@fsky.io>

pkgname=gibdns-luadns-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="gibdns provider for LuaDNS (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://gitfield.org/gibdns/gibdns-luadns"
license=('0BSD')
depends=('ca-certificates')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz::https://gitfield.org/gibdns/${pkgname%-bin}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz")

b2sums_x86_64=('502c0e2c488943c7d36ff40f9e5c531e2b3fd1a74d55b505b91520ee4ccd792b4b8c10eec1d2220ca6580a0f0e8fc7951577f1a78ef92abf97990bbb4929ce1d')
b2sums_aarch64=('fcc06c3f8eaca570a1f8174ef6de81a04190ec9a34537bfe34ed6b881c416c8b203dc0c80c43ff94a0d1671c7121c55824a8c307d7912b1ff996617038fe4c81')

package() {
	cd "$srcdir"

	install -Dm755 "${pkgname%-bin}" "$pkgdir/usr/lib/gibdns/${pkgname%-bin}"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/${pkgname%-bin}/README.md"
}
