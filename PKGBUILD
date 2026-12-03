# Maintainer: amitpadhan525 <amitpadhan525@gmail.com>

pkgname=quickshare-cli
pkgver=1.0.0
_tagver=1.0.0
pkgrel=1
pkgdesc="Cross-platform Quick Share CLI compatible with Android, Windows 11, and Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/amitpadhan525/quickshare-cli"
license=('Apache-2.0')
depends=('glibc' 'dbus' 'bluez' 'networkmanager')
optdepends=('dnsmasq: Wi-Fi hotspot for off-LAN large file receive')
makedepends=('cargo' 'protobuf' 'pkgconf')
provides=('quickshare')
conflicts=('quickshare')
source=("${pkgname}-${_tagver}.tar.gz::${url}/archive/refs/tags/v${_tagver}.tar.gz")
sha256sums=('f2361f0e4bae36f7345d2b72263d794ac9b8b591618e6fdfcae310588471b00f')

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
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 packaging/quickshare-cli.desktop "${pkgdir}/usr/share/applications/quickshare-cli.desktop"
  install -Dm644 packaging/quickshare-cli.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/quickshare-cli.svg"
}
