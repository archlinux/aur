# Maintainer: Râu Cao <raucao@kosmos.org>
pkgname=scruple
pkgver=0.0.6
pkgrel=1
pkgdesc='Minimalist, post-quantum (SQIsign + RandomX) UTXO cryptocurrency node and desktop wallet'
arch=('x86_64')
url='https://scruple.money'
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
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
  'pkgconf'
  'librsvg'       # rsvg-convert, renders the PNG icons
  'mesa'          # OpenGL headers for glutin/glow
  'wayland'
  'libxkbcommon'
  'libxcb'
)
conflicts=('scruple-bin')
# randomx-rs and ring build C/C++ static libraries that fail to link when
# makepkg compiles them with -flto=auto (Arch's default LTO):
#   ld.lld: error: undefined symbol: randomx_calculate_hash
#   ld.lld: error: undefined symbol: ring_core_0_17_14__LIMBS_less_than
options=('!lto')
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/scruple-money/scruple/archive/refs/tags/v$pkgver.tar.gz"
  'money.scruple.wallet.desktop'
  'money.scruple.wallet.metainfo.xml'
)
sha256sums=('0436d5c632460cd180e809de017a3f4d4eba391e8599a56203de6198d9b7ce71'
            '785367c0d2ada23e7a2caeea495dd99a997590d0321471abebe6ae0ec5f53774'
            'f1afbf4253048d5f8bfc18f5f142a0efc0cb79d6696c71884fb1543fc6059492')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --workspace --locked --frozen
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/scruple     "$pkgdir/usr/bin/scruple"
  install -Dm755 target/release/scruple-gui "$pkgdir/usr/bin/scruple-gui"

  # Desktop entry + AppStream metadata (kept alongside this PKGBUILD, since the
  # flatpak packaging directory is not part of the release tarball).
  install -Dm644 "$srcdir/money.scruple.wallet.desktop" \
    "$pkgdir/usr/share/applications/money.scruple.wallet.desktop"
  install -Dm644 "$srcdir/money.scruple.wallet.metainfo.xml" \
    "$pkgdir/usr/share/metainfo/money.scruple.wallet.metainfo.xml"

  # Icons: official scalable SVG plus a few raster sizes derived from it.
  install -Dm644 assets/scruple-icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/money.scruple.wallet.svg"
  for size in 64 128 256 512; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    rsvg-convert -w "$size" -h "$size" assets/scruple-icon.svg \
      -o "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/money.scruple.wallet.png"
  done

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
