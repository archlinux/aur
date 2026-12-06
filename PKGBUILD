# Maintainer: Matthias Braun <me@matthiasbraun.eu>
#
# Split package: transmissiontui (the TUI) and transmissiontui-recorder (the
# optional peer-history recorder, for the machine running Transmission).
#
# namcap reports that a split PKGBUILD needs the packages' dependencies as
# makedepends. That's deliberately not done: nothing is compiled, and it
# would make building transmissiontui-recorder on the Transmission machine
# require Python, which the recorder exists to avoid. AUR helpers install
# only the chosen package's dependencies (from .SRCINFO). namcap's "may not
# be needed" warnings for transmission-cli and sqlite are false positives:
# the scripts run transmission-remote and sqlite3, which namcap can't see.
pkgbase=transmissiontui
pkgname=(transmissiontui transmissiontui-recorder)
pkgver=0.1.0
pkgrel=1
pkgdesc="Terminal UI for a (remote) Transmission daemon"
arch=(any)
url="https://gitlab.com/bullbytes/transmissiontui"
license=(AGPL-3.0-or-later)
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
_raw="https://gitlab.com/bullbytes/transmissiontui/-/raw/v${pkgver}"
source=(
    "transmissiontui-${pkgver}::${_raw}/transmissiontui"
    "transmissiontui-${pkgver}.1::${_raw}/man/transmissiontui.1"
    "transmissiontui-recorder-${pkgver}::${_raw}/transmissiontui-recorder"
    "transmissiontui-recorder-${pkgver}.1::${_raw}/man/transmissiontui-recorder.1"
    "transmissiontui-recorder-${pkgver}@.service::${_raw}/transmissiontui-recorder@.service"
    "LICENSE-${pkgver}::${_raw}/LICENSE"
)
b2sums=('93953019617b8ff770b20be02c35fb2122f5b9013ee586006089cd2ccfda5df1a98f6da2d20cea66f0290f1322c8907be165f7d87f607647e9bbbbd1d38ac2a4'
        '263070910c219fc0b6da0faa6bd7e5d68e2200c0e19b741e90795a3a6146c7a31cbde5802c26e46a3cb9b7de67b45f8942c92ad028748e48a457ff727f72f582'
        '98f0263fcc1b1ce22875eb1790385131bcc4dbe6b8bfedf6c3f4f3efc3c02efbb495b3da73b41dee0bdcbe16085d279f35f225968b0cb040268487b6f4bf9060'
        'ba0cb4206da281bc0ffc5b45c76a0b385a853a4faa6a4601fadd8012b24718a967f53e3a5cbd510831b892547531f62faf0501f586d5acd8c3ff0ee623a1dc0a'
        '63544e5293221a0c7a69230d2b1b7ef68ef21251231b060cd59fcc80678d452585a16727e7ba4d792d99a4c59fc6f49a8a76acc137d30031523b4925d9724dbb'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package_transmissiontui() {
    depends=(python transmission-cli)
    optdepends=('geoip: peer locations without an online service'
                'geoip-database: country data for geoip'
                'geoip-database-extra: city and ISP data for geoip'
                'openssh: peer history recorded on another machine')

    install -Dm755 "transmissiontui-${pkgver}"   "$pkgdir/usr/bin/transmissiontui"
    install -Dm644 "transmissiontui-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui.1"
    install -Dm644 "LICENSE-${pkgver}"           "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_transmissiontui-recorder() {
    pkgdesc="Records which peers a Transmission daemon exchanges data with, for transmissiontui"
    depends=(sh transmission-cli sqlite)

    install -Dm755 "transmissiontui-recorder-${pkgver}"   "$pkgdir/usr/bin/transmissiontui-recorder"
    install -Dm644 "transmissiontui-recorder-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui-recorder.1"
    install -Dm644 "transmissiontui-recorder-${pkgver}@.service" \
        "$pkgdir/usr/lib/systemd/system/transmissiontui-recorder@.service"
    install -Dm644 "LICENSE-${pkgver}"                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
