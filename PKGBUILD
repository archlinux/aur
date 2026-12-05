# Maintainer: Matthias Braun <me@matthiasbraun.eu>
pkgname=way-keystrokes-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Shows keystrokes and mouse clicks as an overlay on Wayland, e.g. for screen recordings"
arch=(x86_64)
url="https://gitlab.com/bullbytes/way-keystrokes"
license=(AGPL-3.0-or-later)
depends=(libxkbcommon dbus)
optdepends=('polkit: reading input for users not in the input group')
provides=(way-keystrokes)
conflicts=(way-keystrokes)
# The binaries are already stripped by CI (see the project's .gitlab-ci.yml),
# so there's nothing left for makepkg to strip and no debug info to split
# into a -debug package.
options=('!strip' '!debug')
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
_registry="https://gitlab.com/api/v4/projects/89922586/packages/generic/way-keystrokes/${pkgver}"
_raw="https://gitlab.com/bullbytes/way-keystrokes/-/raw/v${pkgver}"
source=(
    "way-keystrokes-${pkgver}-x86_64::${_registry}/way-keystrokes-x86_64"
    "way-keystrokes-helper-${pkgver}-x86_64::${_registry}/way-keystrokes-helper-x86_64"
    "LICENSE-${pkgver}::${_raw}/LICENSE"
    "way-keystrokes-${pkgver}.1::${_raw}/man/way-keystrokes.1"
    "eu.matthiasbraun.way-keystrokes-${pkgver}.policy::${_raw}/pkg/eu.matthiasbraun.way-keystrokes.policy"
)
b2sums=('e0e83927fc22c3e87ebe382af46b14fcc9833cfab6022b8ef88c1aee0b5c91b79998ca58685a3b0da6febf4c0e1623641459e006498d7cbbb79ba94d705355d5'
        '14f68d1e3d2b99c70890df37fb8e461b850394d9ba28c70f560e902a005444651372209945994e52ca1989e565d460cff1e8b7880b5e6d2a364f54cc10783eef'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec'
        '69352dc5d54643663e8bf553fe20e347a7edee58d91db9f44781f29089a54bdfcc29173f8b2d6e17a3d52d6aaf5642cef129d2de98a1b51e6f67b81859811efa'
        '633532c3ae849109af125d546c229f03daf0bdc567192102d29f9d895fb4b0c32eb1f866273b7ab2915eaa527372a3274cb4afc7f8202253e30a222b76b77f75')

package() {
    install -Dm755 "way-keystrokes-${pkgver}-x86_64"        "$pkgdir/usr/bin/way-keystrokes"
    install -Dm755 "way-keystrokes-helper-${pkgver}-x86_64" "$pkgdir/usr/lib/way-keystrokes/way-keystrokes-helper"
    install -Dm644 "LICENSE-${pkgver}"                      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "way-keystrokes-${pkgver}.1"             "$pkgdir/usr/share/man/man1/way-keystrokes.1"
    install -Dm644 "eu.matthiasbraun.way-keystrokes-${pkgver}.policy" \
        "$pkgdir/usr/share/polkit-1/actions/eu.matthiasbraun.way-keystrokes.policy"
}
