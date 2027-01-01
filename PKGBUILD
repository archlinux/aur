# Maintainer: Olivier Sobrie <olivier@sobrie.be>
#
# Build from the source tree with "make arch".

pkgname=moncontrol
pkgver=1.0.0
pkgrel=1
pkgdesc='Control brightness, contrast and input of external monitors over DDC/CI'
arch=('any')
url='https://github.com/oso/moncontrol'
license=('GPL-2.0-only')
depends=(
	'ddcutil>=2.2.1'
	'gtk3'
	'libdbusmenu-glib'
	'python'
	'python-cairo'
	'python-gobject'
)
optdepends=('gtk-layer-shell: dock the popup to a screen corner')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('1b2400fef812878167e7169fd8902f3c5fc01d711e44a1c1aeeefd41302e5357')

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir" PREFIX=/usr UNITDIR=/usr/lib/systemd/user \
		install install-service
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	python -m compileall -q -o 0 -o 1 -s "$pkgdir" -p / \
		"$pkgdir/usr/lib/$pkgname"
}
