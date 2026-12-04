# Maintainer: amitpadhan525 <amitpadhan525@gmail.com>

pkgname=quickshare-cli
pkgver=2.0.0
_tagver=2.0.0
pkgrel=1
pkgdesc="Cross-platform Quick Share CLI compatible with Android, Windows 11, and Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/amitpadhan525/quickshare-cli"
license=('Apache-2.0')
depends=('glibc' 'dbus' 'bluez' 'networkmanager' 'iw' 'hostapd' 'dnsmasq' 'polkit' 'python')
optdepends=('dnsmasq: Wi-Fi hotspot DHCP for off-LAN large file receive')
makedepends=('cargo' 'protobuf' 'pkgconf')
provides=('quickshare')
conflicts=('quickshare')
source=("${pkgname}-${_tagver}.tar.gz::${url}/archive/refs/tags/v${_tagver}.tar.gz")
sha256sums=('fa6820447e143fd98bf247db0431d7515052c3345f73d7c7689c6a49c2fa325c')

prepare() {
  cd "${pkgname}-${_tagver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${_tagver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin quickshare
}

check() {
  cd "${pkgname}-${_tagver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "${pkgname}-${_tagver}"
  install -Dm755 target/release/quickshare "${pkgdir}/usr/bin/quickshare"
  install -Dm755 scripts/qs-hotspot.sh "${pkgdir}/usr/bin/qs-hotspot"
  install -Dm755 scripts/qs-doctor.sh "${pkgdir}/usr/bin/qs-doctor"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 packaging/quickshare-cli.desktop "${pkgdir}/usr/share/applications/quickshare-cli.desktop"
  install -Dm644 packaging/quickshare-cli.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/quickshare-cli.svg"
}
