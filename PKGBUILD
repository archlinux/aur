# Maintainer: snogard <snogardb at gmail dot com>

pkgname=zinit
pkgver=3.17.2
pkgrel=1
pkgdesc='A flexible and fast Zsh plugin manager.'
arch=('any')
url='https://github.com/zdharma-continuum/zinit'
license=('MIT')
depends=('git' 'curl' 'zsh')
makedepend=('make')
provides=("zinit")
conflicts=("zinit-git")
source=("zinit-${pkgver}.zip"::"https://github.com/zdharma-continuum/zinit/archive/refs/tags/v${pkgver}.zip")
sha256sums=('e8b4b019dd43f5db11c06950b5f978c1b17480c5734cf7e20f2e120fdd34f916')
install=zinit.install

package() {
    mkdir -p "${pkgdir}/usr/share"
    cp -r "${srcdir}/${pkgname}-${pkgver}" "${pkgdir}/usr/share/${pkgname}"
    make --directory="${pkgdir}/usr/share/${pkgname}"
}

