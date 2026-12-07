pkgname=sidex
pkgver=1.0.0
pkgrel=2
pkgdesc="Extract files from Steam .sim / .sid files (Old Steam games on DVD's)."
arch=('x86_64')
url="https://codeberg.org/CYBERDEV/SIDEx"
license=('GPL-3.0-or-later')
depends=('openssl' 'zlib' 'glibc')
makedepends=('make' 'gcc' 'gzip')
source=(
	"${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz"
)
sha512sums=(
	'e40a21c1409ad5054ad53ac63b2c5b1f70f0a21e27e8640d9e277fbd67dbbb63ad4fd56e9b0b1610eb0339061b2c9379f091d146b7ec1001e5ca2a97b20caa57'
)

build() {
	cd "${pkgname}"
	gzip -f ${pkgname}.1 # compress man page
	make
}

package() {
	cd "${pkgname}"
	install -Dm755 ${pkgname} "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 ${pkgname}.1.gz "${pkgdir}/usr/share/man/man1/${pkgname}.1.gz"
	install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
