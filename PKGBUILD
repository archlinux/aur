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
pkgver=0.3.1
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
b2sums=('ed49cd823ef7ed7979f056d21ba176aaa84e93a4b20d15271b61b38f0ac0a8dbc1866505417187a6275b4452f4a2f2f0675126b4a558834aec5573b713c07f75'
        'cfd0081e62fd3de0eb6517ff334053aeb0a13de39d959f85fd1cde4b2ae96bbcd2c754824c9958eeb30aad2ba882ecfc7764953df66340a5b1c9108fba1a48f1'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "transmissiontui-${pkgver}"   "$pkgdir/usr/bin/transmissiontui"
    install -Dm644 "transmissiontui-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui.1"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
