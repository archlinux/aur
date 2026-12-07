pkgname=didiextract
pkgver=0.1.0
pkgrel=1
pkgdesc="Extract files from Jazz Jackrabbit 2 installers without executing them."
arch=('x86_64')
url="https://codeberg.org/CYBERDEV/didiextract"
license=('GPL-3.0-or-later')
depends=('zlib' 'glibc')
makedepends=('make' 'gcc' 'gzip')
source=(
	"${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz"
)
sha512sums=(
	'9bb9dbddfed6529ee5584dad1da6afbd9612565f1fc0bc6a593688ecf1f76798682024c371f7e93bc0ac1e18eb57455fc18c27447721bd73bd3b7e1fa62f8390'
)

build() {
	cd "${pkgname}"
	gzip -f didiextract.1 # compress man page
	make
}

package() {
	cd "${pkgname}"
	install -Dm755 didiextract "$pkgdir/usr/bin/didiextract"
	install -Dm644 didiextract.1.gz "$pkgdir/usr/share/man/man1/didiextract.1.gz"
	install -Dm644 COPYING "$pkgdir/usr/share/licenses/didiextract/COPYING"
	install -Dm644 README.md "$pkgdir/usr/share/doc/didiextract/README.md"
}
