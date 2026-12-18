# Maintainer: <reg-archlinux AT klein DOT tuxli DOT ch> 
# Contributor: Petar Benke <makepkg@benke.co.uk>

pkgname=cutmp3
pkgver=4.0.1
pkgrel=1
pkgdesc="Edit mp3 (and mp2) files without quality loss"
arch=('any')
url="https://www.puchalla-online.de/cutmp3.html"
license=('GPL')
depends=('readline')
source=("https://github.com/tarjanm-movidius/cutmp3/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('333cc75982ef7ed267814efb5b194d12c30549cc60743251fa4511a740d874fd')

build() {
	cd "${pkgname}-${pkgver}"
	export LDFLAGS="-lm -lreadline -Wl,--no-as-needed"
	make all
}

package() {
	cd "${pkgname}-${pkgver}"
	make PREFIX="${pkgdir}/usr" install
}
