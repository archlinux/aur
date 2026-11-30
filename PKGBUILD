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
