# Maintainer: Mikko Tuomikoski <me AT snoozyman DOT eu>

pkgname=kastio
pkgver=0.2.0
pkgrel=2
pkgdesc="Cast the desktop screen and sound to an LG webOS TV or a USB iPad, and receive casts from an Android phone"
arch=('x86_64')
url="https://github.com/Snoozyman/kastio"
license=('GPL-3.0-or-later' 'MIT OR Apache-2.0')
depends=(
  'alsa-lib'
  'ffmpeg'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libpipewire'
  'libxkbcommon'
  'pipewire'
  'vulkan-icd-loader'
  'xdg-desktop-portal'
)
makedepends=('cargo' 'clang' 'pkgconf')
optdepends=(
  'xdg-desktop-portal-kde: screen sharing on KDE Plasma'
  'xdg-desktop-portal-gnome: screen sharing on GNOME'
  'xdg-desktop-portal-wlr: screen sharing on wlroots compositors'
  'libva-mesa-driver: hardware video encoding on AMD'
  'intel-media-driver: hardware video encoding on Intel'
  'libimobiledevice: cast to an iPad over USB (with the sideloaded receiver)'
  'usbmuxd: cast to an iPad over USB (with the sideloaded receiver)'
)
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6f619e409999198b8d86be7f737c77fa17e46645f3c1ea973fefd6e34d5057ba')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p kastio-desktop
}

check() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release -p kastio-desktop
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 target/release/kastio "${pkgdir}/usr/bin/kastio"

  install -Dm644 apps/assets/icon.svg \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/kastio.svg"

  install -Dm644 LICENSE-MIT LICENSE-APACHE TRADEMARKS.md \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"

  install -Dm644 apps/desktop/linux/kastio.desktop \
    "${pkgdir}/usr/share/applications/kastio.desktop"
}
