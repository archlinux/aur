# Maintainer: Alexandre Bouvier <contact@amb.tf>
pkgname=({otf,ttf,woff2}-marelle)
pkgbase=marelle-fonts
pkgver=1.005
pkgrel=2
pkgdesc="A free cursive font for teaching writing in elementary schools"
arch=('any')
url="https://marelle.forge.apps.education.fr/"
license=('OFL-1.1')
provides=("$pkgbase")
source=("$pkgbase-$pkgver.zip::https://forge.apps.education.fr/api/v4/projects/10339/packages/generic/marelle/v$pkgver/marelle-fonts-v$pkgver.zip")
b2sums=('236fb2b4cc5058b99709d4f7950233d655c6a2aab4b6610b10f699de845f3364bd3309050dd268b483545474022e758fc7bc661acd2c262134e6e5662d17c6c8')

package_otf-marelle() {
	# shellcheck disable=SC2154
	install -Dm644 -t "$pkgdir"/usr/share/fonts/OTF fonts/otf/*.otf
	install -Dm644 -t "$pkgdir"/usr/share/licenses/$pkgname LICENSE
}

package_ttf-marelle() {
	install -Dm644 -t "$pkgdir"/usr/share/fonts/TTF fonts/ttf/*.ttf
	install -Dm644 -t "$pkgdir"/usr/share/licenses/$pkgname LICENSE
}

package_woff2-marelle() {
	install -Dm644 -t "$pkgdir"/usr/share/fonts/WOFF2 fonts/webfonts/*.woff2
	install -Dm644 -t "$pkgdir"/usr/share/licenses/$pkgname LICENSE
}
