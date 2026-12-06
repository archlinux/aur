# Maintainer: Matthias Braun <me@matthiasbraun.eu>
#
# For the machine running Transmission; the TUI itself is the package
# transmissiontui. namcap's "may not be needed" warnings for transmission-cli
# and sqlite are false positives: the script runs transmission-remote and
# sqlite3, which namcap can't see.
pkgname=transmissiontui-recorder
pkgver=0.1.0
pkgrel=1
pkgdesc="Records which peers a Transmission daemon exchanges data with, for transmissiontui"
arch=(any)
url="https://gitlab.com/bullbytes/transmissiontui"
license=(AGPL-3.0-or-later)
depends=(sh transmission-cli sqlite)
# Versioned local source file names: see the transmissiontui PKGBUILD.
_raw="https://gitlab.com/bullbytes/transmissiontui/-/raw/v${pkgver}"
source=(
    "transmissiontui-recorder-${pkgver}::${_raw}/transmissiontui-recorder"
    "transmissiontui-recorder-${pkgver}.1::${_raw}/man/transmissiontui-recorder.1"
    "transmissiontui-recorder-${pkgver}@.service::${_raw}/transmissiontui-recorder@.service"
    "LICENSE-${pkgver}::${_raw}/LICENSE"
)
b2sums=('98f0263fcc1b1ce22875eb1790385131bcc4dbe6b8bfedf6c3f4f3efc3c02efbb495b3da73b41dee0bdcbe16085d279f35f225968b0cb040268487b6f4bf9060'
        'ba0cb4206da281bc0ffc5b45c76a0b385a853a4faa6a4601fadd8012b24718a967f53e3a5cbd510831b892547531f62faf0501f586d5acd8c3ff0ee623a1dc0a'
        '63544e5293221a0c7a69230d2b1b7ef68ef21251231b060cd59fcc80678d452585a16727e7ba4d792d99a4c59fc6f49a8a76acc137d30031523b4925d9724dbb'
        'b6829320f725e3e45c4807ef5deb4738a691fb3ab146d8531b81fdbccd8376a826c8ec76165985cdf37d534f68e395652c96841ba7636c4bd34c49b7c7b3a9ec')

package() {
    install -Dm755 "transmissiontui-recorder-${pkgver}"   "$pkgdir/usr/bin/transmissiontui-recorder"
    install -Dm644 "transmissiontui-recorder-${pkgver}.1" "$pkgdir/usr/share/man/man1/transmissiontui-recorder.1"
    install -Dm644 "transmissiontui-recorder-${pkgver}@.service" \
        "$pkgdir/usr/lib/systemd/system/transmissiontui-recorder@.service"
    install -Dm644 "LICENSE-${pkgver}"                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
