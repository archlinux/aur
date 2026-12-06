# Maintainer: Matthias Braun <me@matthiasbraun.eu>
#
# The optional peer-history recorder, for the machine running Transmission,
# is the separate package transmissiontui-recorder. (Not a split package:
# some AUR helpers, e.g. aura, install every package a PKGBUILD builds.)
# namcap's "may not be needed" warning for transmission-cli is a false
# positive: the script runs transmission-remote, which namcap can't see.
pkgname=transmissiontui
pkgver=0.1.0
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
b2sums=('93953019617b8ff770b20be02c35fb2122f5b9013ee586006089cd2ccfda5df1a98f6da2d20cea66f0290f1322c8907be165f7d87f607647e9bbbbd1d38ac2a4'
        '263070910c219fc0b6da0faa6bd7e5d68e2200c0e19b741e90795a3a6146c7a31cbde5802c26e46a3cb9b7de67b45f8942c92ad028748e48a457ff727f72f582'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "transmissiontui-${pkgver}"   "$pkgdir/usr/bin/transmissiontui"
    install -Dm644 "transmissiontui-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui.1"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
