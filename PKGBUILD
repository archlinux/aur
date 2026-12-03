# Maintainer: Mikko Tuomikoski <me AT snoozyman DOT eu>

pkgname=kastio
pkgver=0.1.0
pkgrel=1
pkgdesc="Cast the desktop screen and sound to an LG webOS TV, and receive casts from an Android phone"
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
)
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7f3ac887d1f2fd68d2bdbcb4eb5484d12a82267e359fd29f8c0b62e7d356f656')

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

  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/kastio.desktop" <<EOF
[Desktop Entry]
Name=Kastio
Comment=Cast the screen and sound to a TV
Exec=/usr/bin/kastio
Icon=kastio
Type=Application
Categories=AudioVideo;Video;Network;
Keywords=cast;tv;screen;mirror;webos;
EOF
}
