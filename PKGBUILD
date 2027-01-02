# Maintainer: Brendan Le Foll <brendan@fridu.org>

pkgname=pcbcraft
pkgver=0.4.0
pkgrel=1
pkgdesc='Open-source electronics design editor for schematics and PCB layouts'
arch=(x86_64)
url="https://github.com/tangency-labs/$pkgname"
license=('MIT OR Apache-2.0' 'OFL-1.1')
depends=(
  glibc
  hicolor-icon-theme
  libgcc
  libx11
  libxcb
  libxcursor
  libxi
  libxkbcommon
  libxkbcommon-x11
  vulkan-icd-loader
  wayland
)
makedepends=(cargo git)
optdepends=(
  'vulkan-driver: Vulkan rendering driver (falls back to OpenGL/EGL without one)'
  'xdg-desktop-portal: native file dialogs'
)
_archive="$pkgname-$pkgver"
source=("$url/archive/refs/tags/v$pkgver/$_archive.tar.gz")
sha256sums=('0a41999345256e0a489cec86abadf1f2752c3c2758882d8a45f9ea1820ed96ac')

_srcenv() {
  cd "$_archive"
  export CARGO_HOME="$srcdir/cargo-home"
  if check_option debug y; then
    export CARGO_PROFILE_RELEASE_DEBUG=2
    export CARGO_PROFILE_RELEASE_STRIP=false
  fi
  if check_option lto y; then
    export CARGO_PROFILE_RELEASE_LTO=thin
  else
    export CARGO_PROFILE_RELEASE_LTO=false
  fi
  export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
  CFLAGS+=' -fno-lto'
  export CARGO_TARGET_DIR=target
  export RUSTUP_TOOLCHAIN=stable
}

prepare() {
  _srcenv
  cargo fetch --locked --target host-tuple
}

build() {
  _srcenv
  cargo build --frozen --release -p pcbcraft -p pcbcraft-cli-bundle
}

check() {
  _srcenv
  cargo test --frozen -p pcbcraft-cli-bundle
  target/release/pcbcraft --help >/dev/null
  [[ "$(target/release/pcbcraft-cli-bundle --version)" == "pcbcraft-cli $pkgver" ]]
}

package() {
  depends+=(libgcc_s.so)
  cd "$_archive"
  install -Dm0755 target/release/pcbcraft "$pkgdir/usr/bin/pcbcraft"
  install -Dm0755 target/release/pcbcraft-cli-bundle "$pkgdir/usr/bin/pcbcraft-cli"
  install -Dm0644 -t "$pkgdir/usr/share/applications/" packaging/linux/io.tangencylabs.pcbcraft.desktop
  install -Dm0644 -t "$pkgdir/usr/share/metainfo/" packaging/linux/io.tangencylabs.pcbcraft.metainfo.xml
  install -Dm0644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/" crates/app/assets/icon/io.tangencylabs.pcbcraft.svg
  install -Dm0644 crates/app/assets/icon/io.tangencylabs.pcbcraft-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/io.tangencylabs.pcbcraft.png"
  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
  install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" \
    LICENSE-APACHE \
    LICENSE-MIT \
    ATTRIBUTION.md \
    crates/geometry/SOLIDCORE-NOTICE \
    crates/chrome/assets/shared-ui/SOLIDCRAFT-UI-LICENSE \
    crates/chrome/assets/ribbon/SOLIDCRAFT-NOTICE
  install -Dm0644 crates/chrome/assets/fonts/ibm-plex-mono/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/ibm-plex-mono-OFL.txt"
  install -Dm0644 crates/chrome/assets/fonts/ibm-plex-sans/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/ibm-plex-sans-OFL.txt"
  install -Dm0644 crates/chrome/assets/fonts/noto-emoji/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/noto-emoji-OFL.txt"
  install -Dm0644 crates/engine/assets/fonts/pcbcraft-technical/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/pcbcraft-technical-OFL.txt"
}
