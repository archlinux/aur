# Maintainer: NGM89 <11584600+NGM89@users.noreply.github.com>
pkgname=synaspi-git
pkgver=r30.1dbff44
pkgrel=1
pkgdesc="fprintd-compatible service for the Synaptics SYNA8007 SPI fingerprint reader (runs the Windows driver)"
arch=('x86_64')
url="https://github.com/NGM89/synaspi"
license=('LGPL-2.1-only' 'LicenseRef-Synaptics-driver')
depends=('fprintd' 'python' 'python-dbus' 'python-gobject' 'openssl' 'libgpiod' 'polkit' 'util-linux')
makedepends=('git' 'gcc' 'make' 'cabextract')
provides=('synaspi')
conflicts=('synaspi')
backup=('etc/synaspi.conf')
install=synaspi.install
options=('!lto')
# Synaptics WBDI "SPI 093" driver 5.5.11.1093 for HP, from the Microsoft Update Catalog.
# It is not redistributed: it is downloaded from Microsoft at build time.
_cab=307f68c9-4148-4452-b225-a70b152e0807_7ccb95dfab73a1acb13adbaba4e612cc9abd6dfc.cab
_drv=synaptics-wbdi-spi-5.5.11.1093.cab
source=("git+https://github.com/NGM89/synaspi.git"
        "${_drv}::https://catalog.s.download.windowsupdate.com/c/msdownload/update/driver/drvs/2021/02/${_cab}")
noextract=("${_drv}")
sha256sums=('SKIP'
            'd28b5d4d5d65a131ed2874e1d262621fc9ba9539a61bad273788e913edc66a19')

pkgver() {
    cd synaspi
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    rm -rf driver
    mkdir driver
    cabextract -q -d driver -F 'synaWudfBioSPI.dll' -F 'synaBscAdapter.dll' "${_drv}"
    # synaspi is tested with exactly these files
    (cd driver && sha256sum -c - <<'SUMS')
d2803feb8e6f4e0b46bc731119b57fcbdb584f5093921a3b870ef56f0fd679a8  synaWudfBioSPI.dll
048b2d7b5a31e99e837a8be3f3b8e05f9e0962027f8511121cd8398246b17cdf  synaBscAdapter.dll
SUMS
}

build() {
    cd synaspi
    make
}

package() {
    cd synaspi
    make DESTDIR="$pkgdir" PREFIX=/usr install
    install -m644 ../driver/synaWudfBioSPI.dll ../driver/synaBscAdapter.dll "$pkgdir/usr/lib/synaspi/driver/"
    install -Dm644 README.md "$pkgdir/usr/share/doc/synaspi/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
