# Maintainer: Matthias Braun <me@matthiasbraun.eu>
#
# For the machine running Transmission; the TUI itself is the package
# transmissiontui.
#
# namcap warns that transmission-cli and sqlite may not be needed. They are:
# the script runs transmission-remote and sqlite3, but namcap only sees
# libraries that binaries link against.
pkgname=transmissiontui-recorder
pkgver=0.3.0
pkgrel=1
pkgdesc="Records which peers a Transmission daemon exchanges data with, for transmissiontui"
arch=(any)
url="https://gitlab.com/bullbytes/transmissiontui"
license=(AGPL-3.0-or-later)
depends=(sh transmission-cli sqlite)
# Every local source file name includes the version: makepkg reuses any
# source file that already exists under its local name (e.g. in an AUR
# helper's build cache), so an unversioned name would make an upgrade use
# the previous version's file, and fail its checksum.
_raw="https://gitlab.com/bullbytes/transmissiontui/-/raw/v${pkgver}"
source=(
    "transmissiontui-recorder-${pkgver}::${_raw}/transmissiontui-recorder"
    "transmissiontui-recorder-${pkgver}.1::${_raw}/man/transmissiontui-recorder.1"
    "transmissiontui-recorder-${pkgver}@.service::${_raw}/transmissiontui-recorder@.service"
    "LICENSE-${pkgver}::${_raw}/LICENSE"
)
b2sums=('cfbe0bb703d7d8ac6f51fe6541b810ab56bf6379f043c818a48d1bb8654643ebfd9f92af23b27bdea4f4df3f239b4382e35eeac5319ddbf278b9d453aeda73e9'
        '7cadf4edffb5a8177b3942e07b8d3c03778563ff7d34011dfdf9275f117e7fcb1d66132943a5b2c24cdc986493a98e47b9d468b8b54c318a33f1c4c179f81b0b'
        '63544e5293221a0c7a69230d2b1b7ef68ef21251231b060cd59fcc80678d452585a16727e7ba4d792d99a4c59fc6f49a8a76acc137d30031523b4925d9724dbb'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "transmissiontui-recorder-${pkgver}"   "$pkgdir/usr/bin/transmissiontui-recorder"
    install -Dm644 "transmissiontui-recorder-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui-recorder.1"
    install -Dm644 "transmissiontui-recorder-${pkgver}@.service" \
        "$pkgdir/usr/lib/systemd/system/transmissiontui-recorder@.service"
    install -Dm644 "LICENSE-${pkgver}"                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
