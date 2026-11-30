# Maintainer: Râu Cao <raucao@kosmos.org>
#
# Development package: tracks the main branch over git. `pkgver()` derives the
# version from the commit count so each new commit sorts higher. For the local
# working tree (uncommitted changes) use build-aux/regent-dev/ instead.
pkgname=regent-git
pkgver=r0.0.0
pkgrel=1
pkgdesc="Remote signer for Nostr (NIP-46) — development build"
arch=('x86_64')
url="https://gitea.kosmos.org/raucao/regent"
license=('Unlicense')
depends=('gtk4' 'libadwaita' 'glib2' 'glibc' 'gcc-libs')
makedepends=('cargo' 'meson' 'blueprint-compiler' 'git')
# makepkg's default `lto` appends `-flto=auto` to CFLAGS, and ring and
# secp256k1-sys compile their C through the `cc` crate, which honours it. rustc's
# final link never passes `-flto`, so GCC's LTO plugin does not run and lld
# reports the C symbols as undefined ("undefined symbol:
# rustsecp256k1_v0_10_0_…"). Disable the C-flag-level LTO; Rust's own
# `lto = true` (Cargo.toml) is unaffected.
options=('!lto')
provides=('regent')
conflicts=('regent')
source=("$pkgname::git+https://gitea.kosmos.org/raucao/regent.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$pkgname"
  export CARGO_TARGET_DIR=target
  meson setup --prefix=/usr --buildtype=release -Dprofile=default _build
  meson compile -C _build
}

package() {
  cd "$pkgname"
  DESTDIR="$pkgdir" meson install -C _build --no-rebuild
}
