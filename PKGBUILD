# Maintainer: HamRadioOnline
pkgname=airscout-rs-bin
pkgver=1.4.5.1.001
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
sha256sums_x86_64=('b6987d19c1a1e3167ba137bc93072f37fa4c5b0ea1657c18d5cc2207306f857c')
source_aarch64=("AirScout-RS-v${pkgver}-linux-arm64.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-arm64.pkg.tar.zst")
sha256sums_aarch64=('e1d792d8a4a84eee512b5106c62a9d99c24fe72be5487a2c17eed7c9b981c299')
source_armv7h=("AirScout-RS-v${pkgver}-linux-armhf.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-armhf.pkg.tar.zst")
sha256sums_armv7h=('e69c6cbf8e63f937d74b68dcb7b9a0cfcde85dbae34ddb51637bb52ac4152d85')
source_i686=("AirScout-RS-v${pkgver}-linux-i686.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-i686.pkg.tar.zst")
sha256sums_i686=('1d97d72698955068cb5cd3356529d6577f1a889dd8808d06e450a13f1c731f09')

package() {
    cp -a "${srcdir}/usr" "${pkgdir}/"
    cp -a "${srcdir}/etc" "${pkgdir}/"
}
