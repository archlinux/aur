# Maintainer: HamRadioOnline
pkgname=airscout-rs
pkgver=1.4.5.1.002
pkgrel=1
pkgdesc="Aircraft tracking and aircraft scatter prediction for amateur radio"
arch=('x86_64' 'aarch64' 'armv7h' 'i686')
url="https://github.com/HamRadioOnline/AirScout-RS"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'gtk3' 'alsa-lib' 'libayatana-appindicator' 'xdotool' 'libx11' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libglvnd' 'mesa' 'vulkan-icd-loader' 'vulkan-swrast' 'adwaita-icon-theme' 'hicolor-icon-theme' 'systemd')
makedepends=('cargo' 'gcc' 'pkgconf' 'gtk3' 'alsa-lib' 'libayatana-appindicator' 'xdotool')
options=('!lto')
provides=('airscout-rs')
conflicts=('airscout-rs-bin' 'airscout-rs-git')
backup=('etc/airscout-planeserver/planeserver.toml')
install=arch-install
source=("airscout-rs-${pkgver}-source.tar.gz::https://github.com/HamRadioOnline/AirScout-RS/releases/download/v${pkgver}/airscout-rs-${pkgver}-source.tar.gz")
sha256sums=('510eef76cf4f8ac4bda045a64f3d18d8dd5c91074cdaee2bd43f4a41930065e9')

build() {
    cd "${srcdir}/airscout-rs-${pkgver}"
    cargo build --workspace --bins --release --locked
}

package() {
    cd "${srcdir}/airscout-rs-${pkgver}"
    mkdir -p stage/bin
    for program in airscout airscout-planeserver airscout-cli catcheck elevation-tile-gen maptile-gen; do
        cp "target/release/${program}" "stage/bin/${program}"
    done
    cp README.md LICENSE NOTICE stage/
    packaging/linux/install-root.sh stage "${pkgdir}"
}
