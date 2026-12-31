# Maintainer: Hartmut Seichter <hartmut@technotecture.com>
actualname=librealsense
pkgname="${actualname}-legacy" # suffix to avoid collision with newer version
pkgver=1.12.4
tags=v${pkgver}
pkgrel=3
pkgdesc="Intel® RealSense™ SDK 1.2.x is a cross-platform API for Intel® RealSense™ F200, SR300, R200, LR200 and the ZR300"
arch=('x86_64')
url="https://github.com/realsenseai/${actualname}"
license=('Apache')
makedepends=('cmake')
depends=('glfw' 'libusb')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")

sha256sums=('b551a7eae879825f1bd912b79b18cbad04e0fb18b53b2a7d09a5333e9dd8cbf7')

build() {
local cmake_options=(
    -B build
    -S "${actualname}-${pkgver}"
    -D CMAKE_POLICY_VERSION_MINIMUM=3.5
    -D CMAKE_INSTALL_PREFIX='/usr'
    -D CMAKE_INSTALL_LIBDIR='lib'
    -D CMAKE_INSTALL_SBINDIR='bin'
    -D CMAKE_INSTALL_SYSCONFDIR='/etc'
    -D CMAKE_BUILD_TYPE=None
    -D BUILD_SHARED_LIBS=true
    -D BUILD_UNIT_TESTS=off
    -D BUILD_EXAMPLES=false
    )
cmake "${cmake_options[@]}"
cmake --build build
}

package() {
    local srcroot="${srcdir}/${actualname}-${pkgver}"
    DESTDIR="${pkgdir}" cmake --install build
    install -Dm644 "${srcroot}/config/99-realsense-libusb.rules" "${pkgdir}/etc/udev/rules.d/99-realsense-legacy-libusb.rules"
    install -Dm755 "${srcroot}/config/usb-R200-in_udev" ${pkgdir}/usr/local/bin/usb-R2100-in_udev
    install -Dm755 "${srcroot}/config/usb-R200-in" ${pkgdir}/usr/local/bin/usb-R200-in
}
