# Maintainer: T-1990 <address at domain dot>

pkgname=ttf-heebo
pkgver=1
pkgrel=1
pkgdesc="Heebo is a Hebrew and Latin typeface family that is based on Roboto"
arch=('any')
license=('OFL-1.1')
source=('git+https://github.com/OdedEzer/heebo.git')
sha256sums=(SKIP)

package() {
	install -Dm644 "$srcdir/heebo/fonts/ttf/"*.ttf -t "${pkgdir}/usr/share/fonts/TTF"
}
