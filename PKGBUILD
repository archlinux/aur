# Maintainer: Prietus <prietus@live.com>
pkgname=alt-live-git
pkgver=r2.7410a4b
pkgrel=1
pkgdesc="Live key remapping and per-key colour for the Drop ALT (v1) keyboard"
arch=('x86_64' 'aarch64')
url="https://github.com/prietus/alt-live"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'systemd-libs' 'libxkbcommon' 'libglvnd')
optdepends=('wayland: Wayland session support'
            'libx11: X11 session support')
makedepends=('cargo' 'git')
provides=('alt-live')
conflicts=('alt-live')
options=('!lto')
source=("alt-live::git+https://github.com/prietus/alt-live.git")
sha256sums=('SKIP')

pkgver() {
  cd alt-live
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd alt-live
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd alt-live
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Keep the build directory out of the binary's panic messages.
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src"
  cargo build --frozen --release
}

package() {
  cd alt-live
  install -Dm755 target/release/alt-live "$pkgdir/usr/bin/alt-live"
  install -Dm644 linux/alt-live.desktop "$pkgdir/usr/share/applications/alt-live.desktop"
  install -Dm644 linux/50-alt-live.rules "$pkgdir/usr/lib/udev/rules.d/50-alt-live.rules"
  install -Dm644 README.md "$pkgdir/usr/share/doc/alt-live/README.md"
}
