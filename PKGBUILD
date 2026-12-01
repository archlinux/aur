# Maintainer: Râu Cao <raucao@kosmos.org>
#
# Stable package: builds the tarball attached to a Gitea release and checks its
# GPG signature against `_fingerprint`. The AUR copy always carries the real
# sha256 for the tarball and the real fingerprint — build-aux/release.sh writes
# both before pushing. `_tag` is the upstream version; `pkgver` drops the dot in
# a pre-release suffix because pacman orders `1.0.0beta1` below `1.0.0`, while
# `1.0.0beta.1` would be seen as newer (see build-aux/release.sh's arch_version).
pkgname=regent
pkgver=0.9.3
pkgrel=1
_tag=0.9.3
_fingerprint=5306FC8F1361E469C2E4CF5637036C356E56CC51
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
sha256sums=('a26aeb114dd7ab505af23ca8103357e861f07aa8320de9061dafc151f7b78720' 'SKIP')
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
