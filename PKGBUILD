# Maintainer: Matthias Braun <me@matthiasbraun.eu>
#
# For the machine running Transmission; the TUI itself is the package
# transmissiontui.
#
# namcap warns that transmission-cli and sqlite may not be needed. They are:
# the script runs transmission-remote and sqlite3, but namcap only sees
# libraries that binaries link against.
pkgname=transmissiontui-recorder
pkgver=0.1.1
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
b2sums=('6939021947f08d96fad7e741119eec1a4bc6ace647ecc6d671c0056bd913d9139db1bd060f84f3e5dec2fddb63afa668bb9b966f050eb85212a1454356459771'
        '6fa6a058e52e62194b8fa55cc40f05b9b1307d2333763de41063f89bd7129604e2ff15312fbcf5e2f7f5abdefc613c93a8801f8b62b3a4667b710057d06afe2d'
        '63544e5293221a0c7a69230d2b1b7ef68ef21251231b060cd59fcc80678d452585a16727e7ba4d792d99a4c59fc6f49a8a76acc137d30031523b4925d9724dbb'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "transmissiontui-recorder-${pkgver}"   "$pkgdir/usr/bin/transmissiontui-recorder"
    install -Dm644 "transmissiontui-recorder-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui-recorder.1"
    install -Dm644 "transmissiontui-recorder-${pkgver}@.service" \
        "$pkgdir/usr/lib/systemd/system/transmissiontui-recorder@.service"
    install -Dm644 "LICENSE-${pkgver}"                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
