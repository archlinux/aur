# Maintainer: Râu Cao <raucao@kosmos.org>
pkgname=scruple
pkgver=0.1.1
pkgrel=1
pkgdesc='Minimalist, post-quantum (SQIsign + RandomX) UTXO cryptocurrency node and desktop wallet'
arch=('x86_64')
url='https://scruple.money'
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'  # icons installed under /usr/share/icons/hicolor
  'libglvnd'      # libGL / libEGL / libGLX (egui/glow renderer)
  'libxkbcommon'  # keyboard handling (winit)
  'wayland'
  'libxcb'
  'libx11'
  'libxcursor'
  'libxrandr'
  'libxi'
  'libxinerama'
  'libxrender'
  'libxfixes'
)
makedepends=(
  'rust'
  'cmake'
  'librsvg'       # rsvg-convert, renders the PNG icons
)
conflicts=('scruple-bin')
# randomx-rs and ring build C/C++ static libraries that fail to link when
# makepkg compiles them with -flto=auto (Arch's default LTO):
#   ld.lld: error: undefined symbol: randomx_calculate_hash
#   ld.lld: error: undefined symbol: ring_core_0_17_14__LIMBS_less_than
options=('!lto')
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/scruple-money/scruple/archive/refs/tags/v$pkgver.tar.gz"
)
sha256sums=('f19c36a7883d6998174d53bc5fd54db5dca232097d75151f4692b7750099ba43')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"

  # The upstream metainfo is written for Flatpak; reword the CLI hint for this
  # native package, which installs /usr/bin/scruple.
  sed -i 's|is included and runs with: flatpak run --command=scruple money\.scruple\.wallet\.|is included and can be run as: scruple.|' \
    packaging/flatpak/money.scruple.wallet.metainfo.xml
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --workspace --frozen

  # Render raster icons here (not in package()) so they are created with 0644
  # regardless of the builder's umask.
  mkdir -p icons
  for size in 64 128 256 512; do
    rsvg-convert -w "$size" -h "$size" assets/scruple-icon.svg \
      -o "icons/money.scruple.wallet-${size}.png"
  done
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/scruple     "$pkgdir/usr/bin/scruple"
  install -Dm755 target/release/scruple-gui "$pkgdir/usr/bin/scruple-gui"

  # Desktop entry + AppStream metadata from the tarball's packaging/flatpak/.
  install -Dm644 packaging/flatpak/money.scruple.wallet.desktop \
    "$pkgdir/usr/share/applications/money.scruple.wallet.desktop"
  install -Dm644 packaging/flatpak/money.scruple.wallet.metainfo.xml \
    "$pkgdir/usr/share/metainfo/money.scruple.wallet.metainfo.xml"

  # Icons: official scalable SVG plus a few raster sizes rendered in build().
  install -Dm644 assets/scruple-icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/money.scruple.wallet.svg"
  for size in 64 128 256 512; do
    install -Dm644 "icons/money.scruple.wallet-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/money.scruple.wallet.png"
  done

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
