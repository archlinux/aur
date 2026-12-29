# Maintainer: Majorana Oedipus <majoranaoedipus@posteo.org>
# Contributor: Coelacanthus <coelacanthus@outlook.com>

pkgname=otf-fandol
pkgver=0.4
pkgrel=1
pkgdesc='Four basic fonts for Chinese typesetting: Song, Hei, Kai, Fang'
license=('GPL3')
depends=()
makedepends=()
arch=('any')
url='https://www.ctan.org/pkg/fandol'
source=('https://mirrors.ctan.org/obsolete/fonts/fandol.zip')
b2sums=('417b3d808d16dac796ad005e540135a5af7bf93ef256ddabbad63c05c0df053695e7f3044db54434ebaaf7e4d9eb1a02e93eccbea13b99d7a1954c30cce23a41')

package() {
	cd "$srcdir"
	install -d "$pkgdir"/usr/share{/fonts/OTF,/licenses/$pkgname}
	cp fandol/*.otf "$pkgdir/usr/share/fonts/OTF"
	cp fandol/COPYING "$pkgdir/usr/share/licenses/$pkgname"
}

