# Maintainer: J. Nathanael Philipp (jnphilipp) <nathanael@philipp.land>

pkgname=nitrokey-app2
pkgver=2.8.0
pkgrel=1
pkgdesc="Nitrokey management application for Nitrokey 3 devices"
arch=("any")
url="https://github.com/Nitrokey/nitrokey-app2"
license=("Apache-2.0")
depends=(
    "hicolor-icon-theme"
    "pyside6"
    "python-click"
    "python-fido2"
    "python-nitrokey"
    "python-pyudev"
    "python-qt-material"
    "python-usb_monitor"
    "qt6-svg"
    "qt6-tools"
)
makedepends=(python-{build,installer,poetry})
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=("2dd7bee7e451e63a10159197423394346cbdcf2196fa152d23ad5712a05abe12")

build() {
	cd ${pkgname}-${pkgver}
	python -m build --wheel --no-isolation
}

package() {
    cd ${pkgname}-${pkgver}
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dv meta/com.nitrokey.nitrokey-app2.desktop "$pkgdir/usr/share/applications/com.nitrokey.nitrokey-app2.desktop"
    install -Dvm 644 meta/nk-app2.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.nitrokey.nitrokey-app2.svg"
}
