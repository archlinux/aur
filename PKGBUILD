# Maintainer: syrupderg <syrupderg at proton dot me>

pkgname=fa617nsr-linux-fn-brightness-fix
pkgver=1.0.0
pkgrel=1
pkgdesc="Make the Fn+F7/F8 screen brightness keys work on the ASUS TUF Gaming A16 (FA617NSR)"
arch=('any')
url="https://github.com/syrupderg/fa617nsr-linux-fn-brightness-fix"
license=('GPL-3.0-or-later')
depends=('mkinitcpio')
makedepends=('acpica')
backup=('etc/mkinitcpio.conf.d/fa617nsr-fnkeys.conf')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('71afa77d6c563fa66660efd7fec6dc4ec47ce67aa8152b94606cabf5e8983ec6')

build() {
	cd "$pkgname-$pkgver"
	iasl -p "$srcdir/ssdt-fa617nsr-lcd-hotkeys" ssdt-fa617nsr-lcd-hotkeys.dsl
}

package() {
	# mkinitcpio's own pacman hook rebuilds the images when this file is
	# installed, upgraded or removed.
	install -Dm644 ssdt-fa617nsr-lcd-hotkeys.aml \
		"$pkgdir/usr/lib/initcpio/acpi_override/ssdt-fa617nsr-lcd-hotkeys.aml"

	cd "$pkgname-$pkgver"
	# Same path as install.sh uses, so pacman refuses to install over a manual setup.
	install -Dm644 initramfs/mkinitcpio.conf "$pkgdir/etc/mkinitcpio.conf.d/fa617nsr-fnkeys.conf"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
