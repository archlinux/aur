# Maintainer: Dane Hobrecht <dhobrech@uci.edu>

pkgname=fzd-bin
pkgver=1.0.7
pkgrel=1
pkgdesc="Fuzzy-found file or URL opener in the user's default application."
arch=('any')
url="https://github.com/danehobrecht/fzd"
license=('GPL')
depends=("fzf" "xdg-utils")
source=("https://github.com/danehobrecht/fzd/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('368ddfdcba00e38bcf10ac581c47c585bd12ea1f85fb978e895a695cf6f75886')

package() {
	mkdir -p "${pkgdir}/usr/bin"
	cp -r "${srcdir}/fzd-${pkgver}/fzd" "${pkgdir}/usr/bin/fzd"
	chmod +x "${pkgdir}/usr/bin/fzd"
}