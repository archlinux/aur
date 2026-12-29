# Maintainer: Ishaan Jindal <ishaanjindal2006@gmail.com>

pkgname=corrodex
pkgver=0.5.0
pkgrel=1
pkgdesc='A native file manager written in Rust with Rune'
arch=('x86_64')
url='https://github.com/ishaan-jindal/corrodex'
license=('GPL-3.0-only')
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libx11' 'libxcb'
         'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader'
         'wayland')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9a0a57a89d892c9eaa46d9a37c2efaa675f3668239f919a9c04c370b2eb11aab')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --all-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
  install -Dm0644 assets/corrodex.desktop "$pkgdir/usr/share/applications/corrodex.desktop"
  install -Dm0644 assets/corrodex-icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/corrodex.png"
  install -Dm0644 assets/corrodex-icon-small.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/corrodex.png"
  install -Dm0644 assets/corrodex-icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/corrodex.svg"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
