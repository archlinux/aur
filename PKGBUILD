# Maintainer: CYBERDEV
pkgname=defactory
pkgver=0.1.0
pkgrel=2
pkgdesc="Extract files from Indigo Rose Setup Factory installers without executing them."
arch=('x86_64')
url="https://codeberg.org/CYBERDEV/defactory"
license=('GPL-3.0-or-later')
depends=('zlib' 'glibc')
makedepends=('make' 'gcc' 'gzip')
source=(
	"${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz"
)
sha512sums=(
	'9e5e60f4588ceb0b202204782704e6b771f08ff209c2b5313be67178d324da1b86ad1946c17e20921bbcfafef4c1706a0262dc9ca0560f59db531570f02616d0'
)

build() {
	cd "${pkgname}"
	gzip -f defactory.1 # compress man page
	make
}

package() {
	cd "${pkgname}"
	install -Dm755 defactory "$pkgdir/usr/bin/defactory"
	install -Dm644 defactory.1.gz "$pkgdir/usr/share/man/man1/defactory.1.gz"
	install -Dm644 COPYING "$pkgdir/usr/share/licenses/defactory/COPYING"
	install -Dm644 README.md "$pkgdir/usr/share/doc/defactory/README.md"
}
