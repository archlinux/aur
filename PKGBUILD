# Maintainer: Jurek Kołosowski <jurek@kolosowscy.pl>
pkgname=krunner-yubikey-oath
pkgver=3.0.0
pkgrel=1
pkgdesc="YubiKey and Nitrokey OATH (TOTP/HOTP) codes in KRunner, for KDE Plasma 6.8 and newer"
arch=('x86_64')
url="https://github.com/jkolo/yubikey-oath-krunner"
license=('GPL-3.0-or-later')
depends=(
    'qt6-base'
    'qt6-declarative'
    'kcmutils'
    'kconfig'
    'kcoreaddons'
    'kguiaddons'
    'ki18n'
    'kirigami'
    'knotifications'
    'krunner'
    'kwallet'
    'kwidgetsaddons'
    'kwindowsystem'
    'pcsclite'
    'plasma-workspace>=6.8'
    'qqc2-desktop-style'
    'zxing-cpp'
)
makedepends=(
    'cmake'
    'extra-cmake-modules'
    'clang'
)
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/jkolo/yubikey-oath-krunner/archive/v${pkgver}.tar.gz")
sha256sums=('4456038b67e3f26af667973977b1b67374ecd5c057a2f12413d15dc21aecd245')

build() {
    cd "${srcdir}/yubikey-oath-krunner-${pkgver}"

    cmake --preset clang-release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=OFF \
        -DENABLE_CLANG_TIDY=OFF

    cmake --build build-clang-release -j$(nproc)
}

package() {
    cd "${srcdir}/yubikey-oath-krunner-${pkgver}"
    DESTDIR="${pkgdir}" cmake --install build-clang-release
}
