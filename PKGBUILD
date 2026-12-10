# Maintainer: jpzk <jendrik@madewithtea.com>
#
# Source build of Opensidian for Arch Linux / Omarchy (AUR: opensidian).
# Build flow mirrors CI (packaging/ci/appimage-build.sh): plain
# `cargo build --release` in src-tauri/, no tauri-cli, no npm; ui/ is
# static and embedded at compile time (frontendDist = ../ui).
# prepare/build/check follow the Arch Rust package guidelines.
# Release bump procedure: see README.md next to this file.

pkgname=opensidian
pkgver=0.9.8
pkgrel=1
pkgdesc="Local-first markdown vault editor"
arch=('x86_64' 'aarch64')
url="https://github.com/jpzk/opensidian"
license=('GPL-3.0-or-later')
# full direct-link set as reported by namcap on the built package
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3'
         'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
makedepends=('cargo')
# !lto: makepkg's -flto CFLAGS break linking of the cc-built C parts of
# Rust crates against rustc objects
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9915a758ab6d282f812662c9ec716799d7d0be9fba93ecb3306fb9e05d1c6ad4')

prepare() {
  cd "$pkgname-$pkgver/src-tauri"
  # ignore the rust-toolchain.toml pin so rustup users don't download a
  # toolchain mid-build; use the system/stable rustc.
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver/src-tauri"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver/src-tauri"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --no-fail-fast
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 src-tauri/target/release/opensidian \
    "$pkgdir/usr/bin/opensidian"
  install -Dm644 packaging/flatpak/dev.koto.opensidian.desktop \
    "$pkgdir/usr/share/applications/dev.koto.opensidian.desktop"
  local s
  for s in 48 64 128 256 512; do
    install -Dm644 "packaging/linux/icons/$s.png" \
      "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/dev.koto.opensidian.png"
  done
  install -Dm644 packaging/linux/opensidian.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.koto.opensidian.svg"
}
