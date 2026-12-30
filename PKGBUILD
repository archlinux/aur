# Maintainer: Moritz Schaal <22978275+murkl@users.noreply.github.com>
# Stamped by aur/release.sh at a release, which fills the placeholders.

pkgname=plymouth-theme-arch-os
pkgver=1.1.0
pkgrel=1
pkgdesc='Boot splash of Arch OS for Plymouth'
arch=('any')
url='https://github.com/murkl/plymouth-theme-arch-os'
license=('GPL-2.0-or-later')
depends=('plymouth' 'adwaita-fonts')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('5909a8fedbfed6bed4e7f70f1ef503494203a009560bdf97244772acd66077d8')

package() {
    cd "${pkgname}-${pkgver}"
    make DESTDIR="$pkgdir" PREFIX=/usr install
}
