# Maintainer: HamRadioOnline
pkgname=airscout-rs-bin
pkgver=1.4.5.1.003
pkgrel=1
pkgdesc="Aircraft tracking and aircraft scatter prediction for amateur radio (pre-built)"
arch=('x86_64' 'aarch64' 'armv7h' 'i686')
url="https://github.com/HamRadioOnline/AirScout-RS"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'gtk3' 'alsa-lib' 'libayatana-appindicator' 'xdotool' 'libx11' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libglvnd' 'mesa' 'vulkan-icd-loader' 'vulkan-swrast' 'adwaita-icon-theme' 'hicolor-icon-theme' 'systemd')
provides=('airscout-rs')
conflicts=('airscout-rs' 'airscout-rs-git')
backup=('etc/airscout-planeserver/planeserver.toml')
install=arch-install
source_x86_64=("AirScout-RS-v${pkgver}-linux-x86_64.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-x86_64.pkg.tar.zst")
sha256sums_x86_64=('52c7ffeda36e5e9099a1d51b5e273238594d7689a0b8e0a078ef251d6df99cef')
source_aarch64=("AirScout-RS-v${pkgver}-linux-arm64.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-arm64.pkg.tar.zst")
sha256sums_aarch64=('c2f32fcbe809f91b5f6475c144978d70bca64e6ae6b54cfa76ccd39bee4b06a8')
source_armv7h=("AirScout-RS-v${pkgver}-linux-armhf.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-armhf.pkg.tar.zst")
sha256sums_armv7h=('6a84dfd7e6f96e0e4b54ef1dddb147eb19604ffbc3ea1303c33714f362d0a6f0')
source_i686=("AirScout-RS-v${pkgver}-linux-i686.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-i686.pkg.tar.zst")
sha256sums_i686=('1fa8428dad6eab102c3e8c71bbaab0390bb5582673f9eddb17faac3de3e7b4e0')

package() {
    cp -a "${srcdir}/usr" "${pkgdir}/"
    cp -a "${srcdir}/etc" "${pkgdir}/"
}
