# Maintainer: Aldo Latino <aldolat at gmail dot com>

# The KDE PIM plugin ABI is not stable: rebuild this package after every
# KDE PIM / KMail update, otherwise KMail will not load the plugin.

pkgname=kmail-messageid
pkgver=1.3.0
pkgrel=1
pkgdesc="KMail plugin to copy Message-IDs and find messages by Message-ID"
arch=('x86_64')
url="https://github.com/aldolat/kmail-messageid"
license=('GPL-2.0-or-later')
depends=('kmail' 'messagelib' 'pimcommon' 'akonadi' 'akonadi-mime' 'kmime'
         'ki18n' 'kxmlgui' 'kwidgetsaddons' 'kcoreaddons' 'kconfig' 'qt6-base'
         'glibc' 'libstdc++' 'libgcc')
makedepends=('cmake' 'extra-cmake-modules' 'gettext')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('3e54a8680b3135633419b04395be96b0d7cd2430658550cb69b5c2a4481d8e4d')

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
