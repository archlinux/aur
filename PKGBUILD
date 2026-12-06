# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=way-magnitator-bin
pkgver=0.7.1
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
b2sums=('784c1b1fa2f72a02809fa9772c4c5c01472bd7a986151c1f8cd8a0cf5bd9ab09ce86bb39fe93d9b2f585a369f8acb2d67d4c0e35c3ae5609e820a2b513a8d883'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        '0369af97723b583d1033130b8a0a305778fcbb445f369e25712cd97d794f7242e6ec70db6b938d69c2009e75ad8ef1c7ff04087db896cfa2ff3372ee1e52eb06'
        'eb4ccbe47584a952c330ab992bde216d98a129cb3801c0da7109cfdc2bd7ff4e972dcb50d5a95056dc60e22174d16f065b0634e6aadcfa07b85ddaf164b2936c')

package() {
    install -Dm755 "way-magnitator-${pkgver}-x86_64" "$pkgdir/usr/bin/way-magnitator"
    install -Dm644 "LICENSE-${pkgver}"               "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "way-magnitator-${pkgver}.1"      "$pkgdir/usr/share/man/man1/way-magnitator.1"
    # For KWin versions that only hand screenshots to apps whose desktop file
    # asks for them.
    install -Dm644 "way-magnitator-${pkgver}.desktop" "$pkgdir/usr/share/applications/way-magnitator.desktop"
}
