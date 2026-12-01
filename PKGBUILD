# Maintainer: HamRadioOnline
pkgname=airscout-rs-bin
pkgver=1.4.5.1.002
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
sha256sums_x86_64=('1bca06dae6ced3a6555faf2f9b60692cc927b5d1f3a9945e7ccc91d35ba76992')
source_aarch64=("AirScout-RS-v${pkgver}-linux-arm64.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-arm64.pkg.tar.zst")
sha256sums_aarch64=('aa32fdb5b870dbb389f9628a678422623dbb0dff2a458bae243aef5f74fecf21')
source_armv7h=("AirScout-RS-v${pkgver}-linux-armhf.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-armhf.pkg.tar.zst")
sha256sums_armv7h=('d30d06fc0aa619f9b511e54153473373732be877ec4adaf5b0420417bc3523c3')
source_i686=("AirScout-RS-v${pkgver}-linux-i686.pkg.tar.zst::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/AirScout-RS-v${pkgver}-linux-i686.pkg.tar.zst")
sha256sums_i686=('b0fc6d247fc7a4d3c572744021c4905cd08290584d6822836a385613956192db')

package() {
    cp -a "${srcdir}/usr" "${pkgdir}/"
    cp -a "${srcdir}/etc" "${pkgdir}/"
}
