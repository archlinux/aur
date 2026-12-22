# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The newest state of main, built from source.

pkgname=kudari-cosmic-git
pkgver=0.10.0.r0.gd5fa494
pkgrel=1
pkgdesc='A drop-down terminal for the COSMIC desktop (newest state of main)'
arch=('x86_64')
url='https://github.com/MarcJose/kudari'
# The program contains a copy of alacritty_terminal, which is under Apache-2.0, and the toolkit of
# COSMIC, which is under MPL-2.0. THIRD_PARTY_LICENSES has all the others.
license=('MIT AND Apache-2.0 AND MPL-2.0')
depends=('glibc' 'libgcc' 'libxkbcommon' 'wayland' 'libglvnd' 'hicolor-icon-theme')
optdepends=(
  'vulkan-driver: draw with the graphics card'
  'xdg-desktop-portal-cosmic: choose files'
  'xdg-desktop-portal-gtk: print'
)
makedepends=('git' 'cargo' 'pkgconf')
provides=("kudari-cosmic=$pkgver")
conflicts=('kudari-cosmic')
# The release profile strips the symbols as it links: debug information would only take time to
# build and leave the package of it empty.
options=('!debug')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd kudari
  git describe --long --tags --abbrev=7 --match 'v[0-9]*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd kudari/crates/cosmic
  # Not the toolchain that rustup has as its default, which may be nightly.
  export RUSTUP_TOOLCHAIN=stable
  # rustup updates it only when asked to; cargo would stop later, without saying what to do.
  local needed found
  needed=$(sed -n 's/^rust-version = "\(.*\)"/\1/p' Cargo.toml)
  found=$(rustc --version | cut -d' ' -f2)
  if (($(vercmp "$found" "$needed") < 0)); then
    echo "Kudari needs Rust $needed or newer, but this is $found. Update it, with rustup by: rustup update stable" >&2
    return 1
  fi
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd kudari/crates/cosmic
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

package() {
  cd kudari
  DESTDIR="$pkgdir" tools/install-interface.sh cosmic crates/cosmic/target/release/kudari-cosmic /usr
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 LICENSES/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY_LICENSES-cosmic "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES"
}
