# Maintainer: Aldo Latino <aldolat at gmail dot com>

# The KDE PIM plugin ABI is not stable: rebuild this package after every
# KDE PIM / KMail update, otherwise KMail will not load the plugin.

pkgname=kmail-hide-html-status-bar
pkgver=1.0.0
pkgrel=1
pkgdesc="KMail plugin to hide HTML status bar"
arch=('x86_64')
url="https://github.com/aldolat/kmail-hide-html-status-bar"
license=('GPL-2.0-or-later')
depends=('glibc' 'kcoreaddons' 'kmail' 'libgcc' 'libstdc++' 'pimcommon' 'qt6-base')
makedepends=('cmake' 'extra-cmake-modules')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ba4cbaccfd5da65677d55283edb928786e628a7c82763957c5a66fa6a0f476e3')

build() {
    cmake -B build -S "${pkgname}-${pkgver}" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=OFF \
        -Wno-dev
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
}
