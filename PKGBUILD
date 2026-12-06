# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=way-magnitator-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Screen magnifier and color picker for Sway, Hyprland, KDE Plasma and other Wayland compositors (not GNOME)"
arch=(x86_64)
url="https://gitlab.com/bullbytes/way-magnitator"
license=(AGPL-3.0-or-later)
depends=(libxkbcommon)
provides=(way-magnitator)
conflicts=(way-magnitator)
# The binary is already stripped by CI (see the project's .gitlab-ci.yml),
# so there's nothing left for makepkg to strip and no debug info to split
# into a -debug package.
options=('!strip' '!debug')
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
source=(
    "way-magnitator-${pkgver}-x86_64::https://gitlab.com/api/v4/projects/87137556/packages/generic/way-magnitator/${pkgver}/way-magnitator-x86_64"
    "LICENSE-${pkgver}::https://gitlab.com/bullbytes/way-magnitator/-/raw/v${pkgver}/LICENSE"
    "way-magnitator-${pkgver}.1::https://gitlab.com/bullbytes/way-magnitator/-/raw/v${pkgver}/man/way-magnitator.1"
    "way-magnitator-${pkgver}.desktop::https://gitlab.com/bullbytes/way-magnitator/-/raw/v${pkgver}/data/way-magnitator.desktop"
)
b2sums=('2dd38edd352442110fc30f87ff335aff492c101e2c018dca194a7ea21d745375b4113eb889cc885bdc770ea2db7942f42361ee3264708ebc726b98e4839a7ceb'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        '3cf0788985913f3761986a756427e3bb6b17ac2c366b756eff4b109bd7d9d4ff0bb53314493441a115c2041c2cdc354e0bec2daf6cceeb9ac90d5fe596321fa4'
        '2e7077eae9c4c6a9fd62b7a051a1e69522c23501d1d26d248ce4341f6f1f928796b11ecfed28d0a8cce4ef620945c6abfd6c7c8ebf9c58a716061b8a3e6d2c9e')

package() {
    install -Dm755 "way-magnitator-${pkgver}-x86_64" "$pkgdir/usr/bin/way-magnitator"
    install -Dm644 "LICENSE-${pkgver}"               "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "way-magnitator-${pkgver}.1"      "$pkgdir/usr/share/man/man1/way-magnitator.1"
    # For KWin versions that only hand screenshots to apps whose desktop file
    # asks for them.
    install -Dm644 "way-magnitator-${pkgver}.desktop" "$pkgdir/usr/share/applications/way-magnitator.desktop"
}
