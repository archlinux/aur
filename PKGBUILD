# Maintainer: Mahdi Sarikhani <mahdisarikani@outlook.com>
# Contributor: Lukas Werling <lukas@lwrl.de>
# Contributor: Sefa Eyeoglu <contact@scrumplex.net>

pkgname=sonobus
pkgver=1.7.2
pkgrel=2
pkgdesc="An easy to use application for streaming high-quality, low-latency peer-to-peer audio"
arch=('x86_64' 'aarch64')
url="https://sonobus.net"
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'freetype2' 'glibc' 'libgcc' 'libstdc++' 'opus')
makedepends=('cmake' 'jack' 'libx11' 'libxcursor' 'libxinerama' 'libxrandr')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/sonosaurus/sonobus/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('f09954555a281ff254971ef3af5f9d041102143c6454958b15a11a380680a55d')

build() {
    local cmake_options=(
        -B build
        -S "${pkgname}-${pkgver}"
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
    )
    CXXFLAGS+=' -std=c++17'
    cmake "${cmake_options[@]}"
    cmake --build build -j 14
}

package() {
    install -Dm755 build/SonoBus_artefacts/None/Standalone/sonobus -t "${pkgdir}/usr/bin"
    install -d "${pkgdir}/usr/lib/"{lv2,vst3}
    cp -r build/SonoBus_artefacts/None/VST3/SonoBus.vst3 "${pkgdir}/usr/lib/vst3"
    cp -r build/SonoBusInst_artefacts/None/VST3/SonoBusInstrument.vst3 "${pkgdir}/usr/lib/vst3"
    cp -r build/SonoBus_artefacts/None/LV2/SonoBus.lv2 "${pkgdir}/usr/lib/lv2"

    cd "${pkgname}-${pkgver}"
    install -Dm644 linux/sonobus.desktop -t "${pkgdir}/usr/share/applications"
    install -Dm644 images/sonobus_logo@2x.png "${pkgdir}/usr/share/pixmaps/sonobus.png"
}
