# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The newest state of main, built from source.

pkgname=minamo-git
pkgver=0.1.0.r0.gfb76aba
pkgrel=1
pkgdesc='Retrieve, filter and sort Arch Linux mirrors for pacman (newest state of main)'
arch=('x86_64')
url='https://github.com/MarcJose/minamo'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('git' 'cargo')
provides=("minamo=$pkgver")
conflicts=('minamo')
# The C code of the cryptography cannot be linked into Rust as the bytecode that the LTO of
# makepkg makes. The release profile strips the symbols, so a debug package would be empty.
options=('!lto' '!debug')
backup=('etc/minamo/config')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd minamo
  # Before the first release, the number of commits.
  git describe --long --tags --abbrev=7 --match 'v[0-9]*' 2> /dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' | grep . ||
    printf '0.0.0.r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd minamo
  # Not the toolchain that rustup has as its default, which may be nightly.
  export RUSTUP_TOOLCHAIN=stable
  # rustup updates it only when asked to; cargo would stop later, without saying what to do.
  local needed found
  needed=$(sed -n 's/^rust-version = "\(.*\)"/\1/p' Cargo.toml)
  found=$(rustc --version | cut -d' ' -f2)
  if (($(vercmp "$found" "$needed") < 0)); then
    echo "minamo needs Rust $needed or newer, but this is $found. Update it, with rustup by: rustup update stable" >&2
    return 1
  fi
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd minamo
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd minamo
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  # Some tests change environment variables, which all threads share.
  RUST_TEST_THREADS=1 cargo test --frozen
}

package() {
  cd minamo
  DESTDIR="$pkgdir" tools/install.sh /usr
  install -Dm644 systemd/minamo.conf "$pkgdir/etc/minamo/config"
  mv "$pkgdir/usr/share/licenses/minamo" "$pkgdir/usr/share/licenses/$pkgname"
  # Here as well, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
