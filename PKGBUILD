
# Maintainer: VConet <v-conet@outlook.com>

pkgbase=lib-pcanbasic
pkgname=('lib-pcanbasic' 'lib32-pcanbasic')
pkgver=5.0.2.14
pkgrel=1
pkgdesc="API for the development of applications with PEAK CAN connection for Linux"
arch=('x86_64' 'aarch64')
url="https://www.peak-system.com/fileadmin/media/linux/can-pcan-basic.php"
license=('LGPL')
makedepends=('make')
options=(!lto)

source=(
    "https://www.peak-system.com/produktcd/Develop/PC%20interfaces/Linux/PCAN-Basic_API_for_Linux/PCAN-Basic_Linux-${pkgver}.tar.gz"
)
sha256sums=('7648cf1fe74b80253228a2272670fb401f19c46b016b2de9ae9b54b1abc35aa5')

prepare() {
    cd "$srcdir/PCAN-Basic_Linux-$pkgver/libpcanbasic"

    local _driver_version
    _driver_version=$(awk -F= '/^PACKAGE_VERSION=/ {gsub(/"/, "", $2); print $2}' \
        /usr/src/peak-linux-driver-*/dkms.conf)
    
    sed -i "s#/usr/include/#/usr/src/peak-linux-driver-${_driver_version}/driver/#g" \
        pcanbasic/Makefile

    sed -i "s#/usr/include/#/usr/src/peak-linux-driver-${_driver_version}/driver/#g" \
        pcanbasic/Makefile_latest.mk
}

build() {
    cd "$srcdir/PCAN-Basic_Linux-$pkgver/libpcanbasic"

    make
}

package_lib-pcanbasic() {
    pkgdesc="PEAK CAN Basic API (new)"
    depends=('peak-linux-driver')
    provides=('libpcanbasic.so')

    cd "$srcdir/PCAN-Basic_Linux-$pkgver/libpcanbasic"

    install -Dm755 pcanbasic/lib/libpcanbasic.so \
        "$pkgdir/usr/lib/libpcanbasic.so"

    install -Dm755 pcanbasic/lib/libpcanbasic.so."${pkgver%.*}" \
        "$pkgdir/usr/lib/libpcanbasic.so.${pkgver%.*}"

    install -Dm755 pcanbasic/lib/libpcanbasic.so."${pkgver%%.*}" \
        "$pkgdir/usr/lib/libpcanbasic.so.${pkgver%%.*}"
}

# 32-bit package
package_lib32-pcanbasic() {
    pkgdesc="PEAK CAN Basic API (32-bit, new)"
    arch=('x86_64')
    depends=('lib32-glibc' 'peak-linux-driver')
    provides=('libpcanbasic.so')

    cd "$srcdir/PCAN-Basic_Linux-$pkgver/libpcanbasic"

    install -Dm755 pcanbasic/lib32/libpcanbasic.so \
        "$pkgdir/usr/lib32/libpcanbasic.so"

    install -Dm755 pcanbasic/lib32/libpcanbasic.so."${pkgver%.*}" \
        "$pkgdir/usr/lib32/libpcanbasic.so.${pkgver%.*}"

    install -Dm755 pcanbasic/lib32/libpcanbasic.so."${pkgver%%.*}" \
        "$pkgdir/usr/lib32/libpcanbasic.so.${pkgver%%.*}"
}
