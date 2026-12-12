# hatter-icon-theme-bin
# depends: built index.theme Inherits chain (variants -> Hatter -> Adwaita,hicolor) + gtk-update-icon-cache pacman icon-cache hook, resolved against core+extra 2026-12-12; build.sh dies without rsync (Yaru recolour)
pkgname=hatter-icon-theme-bin
pkgver=4.3
pkgrel=1
pkgdesc="Rounded-square icon theme for GNOME with colour and Yaru variants"
arch=('any')
url="https://github.com/Mibea/Hatter"
license=('GPL-3.0-or-later')
depends=('gtk-update-icon-cache'
         'hicolor-icon-theme')
makedepends=('rsync')
optdepends=('adwaita-icon-theme: fallback icons inherited by the base theme (Inherits=Adwaita,hicolor)')
source=("Hatter-${pkgver}.tar.gz::https://github.com/Mibea/Hatter/archive/refs/tags/V${pkgver}.tar.gz")
sha256sums=('e990efd55eef7d53723bb6c2661744bccd24d5df46ce75c2d7e74e71c139870f')
build() {
    cd "${srcdir}/Hatter-${pkgver}"
    bash ./build.sh --all --dest "${srcdir}/dist" --version "${pkgver}" --whitespace fail
}
package() {
    install -dm755 "${pkgdir}/usr/share/icons"
    cp -a "${srcdir}/dist/." "${pkgdir}/usr/share/icons/"

    find "${pkgdir}/usr/share/icons" -name 'gen-index-theme.sh' -delete
    find "${pkgdir}/usr/share/icons" -name 'icon-theme.cache' -delete

    install -Dm644 "${srcdir}/Hatter-${pkgver}/COPYING" "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
}
