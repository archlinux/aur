# Maintainer: Râu Cao <raucao@kosmos.org>
#
# Stable package: builds the tarball attached to a Gitea release and checks its
# GPG signature against `_fingerprint`. The AUR copy always carries the real
# sha256 for the tarball and the real fingerprint — build-aux/release.sh writes
# both before pushing. `_tag` is the upstream version; `pkgver` drops the dot in
# a pre-release suffix because pacman orders `1.0.0beta1` below `1.0.0`, while
# `1.0.0beta.1` would be seen as newer (see build-aux/release.sh's arch_version).
pkgname=regent
pkgver=0.9.1
pkgrel=1
_tag=0.9.1
_fingerprint=A180EE9789FA15E71B1C2F6BC4FC4AAA54ED62FF
pkgdesc="Remote signer for Nostr (NIP-46)"
arch=('x86_64')
url="https://gitea.kosmos.org/raucao/regent"
license=('Unlicense')
depends=('gtk4' 'libadwaita' 'glib2' 'glibc' 'gcc-libs')
makedepends=('cargo' 'meson' 'blueprint-compiler')
# makepkg's default `lto` appends `-flto=auto` to CFLAGS, and ring and
# secp256k1-sys compile their C through the `cc` crate, which honours it. rustc's
# final link never passes `-flto`, so GCC's LTO plugin does not run and lld
# reports the C symbols as undefined ("undefined symbol:
# rustsecp256k1_v0_10_0_…"). Disable the C-flag-level LTO; Rust's own
# `lto = true` (Cargo.toml) is unaffected.
options=('!lto')
_release="https://gitea.kosmos.org/raucao/regent/releases/download/v$_tag"
source=("$pkgname-$_tag.tar.xz::$_release/$pkgname-$_tag.tar.xz"
        "$pkgname-$_tag.tar.xz.asc::$_release/$pkgname-$_tag.tar.xz.asc")
sha256sums=('2e9047afac3d6438cb3817cc15fa82d48626efc20ce4ab4ef2649baac74ca5c3' 'SKIP')
validpgpkeys=("$_fingerprint")

prepare() {
  cd "$pkgname-$_tag"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$_tag"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  meson setup --prefix=/usr --buildtype=release -Dprofile=default _build
  meson compile -C _build
}

package() {
  cd "$pkgname-$_tag"
  DESTDIR="$pkgdir" meson install -C _build --no-rebuild
}
