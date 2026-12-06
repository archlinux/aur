# Maintainer: Matthias Braun <me@matthiasbraun.eu>
#
# The optional peer-history recorder, for the machine running Transmission,
# is the separate package transmissiontui-recorder. It isn't built from this
# PKGBUILD as a split package because some AUR helpers, e.g. aura, install
# every package a PKGBUILD builds.
#
# namcap warns that transmission-cli may not be needed. It is: the script
# runs transmission-remote, but namcap only sees libraries that binaries
# link against.
pkgname=transmissiontui
pkgver=0.1.1
pkgrel=1
pkgdesc="Terminal UI for a (remote) Transmission daemon"
arch=(any)
url="https://gitlab.com/bullbytes/transmissiontui"
license=(AGPL-3.0-or-later)
depends=(python transmission-cli)
optdepends=('geoip: peer locations without an online service'
            'geoip-database: country data for geoip'
            'geoip-database-extra: city and ISP data for geoip'
            'openssh: peer history recorded on another machine')
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
_raw="https://gitlab.com/bullbytes/transmissiontui/-/raw/v${pkgver}"
source=(
    "transmissiontui-${pkgver}::${_raw}/transmissiontui"
    "transmissiontui-${pkgver}.1::${_raw}/man/transmissiontui.1"
    "LICENSE-${pkgver}::${_raw}/LICENSE"
)
b2sums=('d7b26cebb49207b44667a6881a61a2cd273ab3cbd961d6c860c2ba25cdc4ef1568ca87d89b7ad04c7a78c440f20fb56342b42958caedcb7c1c33f100c38842ce'
        '5f5d3b79199277fea22d6e20a64416c84452462a93fabbcaeb626d3b01192b8ba2f9234b10087008a679304e8eb97e4ae5df0bfe28b18cd0e79393656c13c2ce'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "transmissiontui-${pkgver}"   "$pkgdir/usr/bin/transmissiontui"
    install -Dm644 "transmissiontui-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui.1"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
