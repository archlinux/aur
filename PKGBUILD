# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=way-magnitator-bin
pkgver=0.7.2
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
b2sums=('5b0a6ee4adc5030026ee2dec66a8651a95d141b8216f6588e2a9419fbecbdfcd2c5263ed9f21437f15b8d8f3f23a73eaf0ab993a6cb2cda9859aead285bc1d13'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        '92048317bb52b0656307daa33e6713bc001992e2afa15d01a5c0524204980a03b8873d31dc2e30041f7b5d0ee8ee598de6d6d42b02c9aa227f6aaefe9a088d06'
        'c72e14a87a5486bf3247bb3071a1f6efd854609a74fc6e428d05432343fbb6d155e32b965b8f01b161983dde5af4c93404df0174cea74552e8982fccf3a8a008')

package() {
    install -Dm755 "way-magnitator-${pkgver}-x86_64" "$pkgdir/usr/bin/way-magnitator"
    install -Dm644 "LICENSE-${pkgver}"               "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "way-magnitator-${pkgver}.1"      "$pkgdir/usr/share/man/man1/way-magnitator.1"
    # For KWin versions that only hand screenshots to apps whose desktop file
    # asks for them.
    install -Dm644 "way-magnitator-${pkgver}.desktop" "$pkgdir/usr/share/applications/way-magnitator.desktop"
}
