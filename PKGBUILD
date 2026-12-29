# Maintainer: Kohei Wada <https://github.com/Kohei-Wada>
#
# Kept in-tree as the source of truth; the AUR copy lives in
# aur.archlinux.org/ttymap.git.
#
# Don't bump pkgver or sha256sums by hand: on each release
# .github/workflows/aur.yml sets them from the tag, builds and installs
# the package from a git clone as an AUR helper would, pushes this file
# and a fresh .SRCINFO to the AUR only if that worked, and commits it
# back to main.

pkgname=ttymap
pkgver=0.21.0
pkgrel=1
pkgdesc='The world in your terminal. Pan it, tilt it into 3D, fly over it, and script all of it in Lua.'
arch=('x86_64' 'aarch64')
url='https://github.com/Kohei-Wada/ttymap'
license=('MIT' 'Apache-2.0' 'OFL-1.1' 'ODbL-1.0')
depends=('git' 'glibc' 'libgcc' 'openssl')
makedepends=('cargo')
# mlua compiles Lua 5.4 from vendored C sources. Under makepkg's
# default `lto` option that C code is built with -flto=auto, so the
# static lib carries GCC LTO IR that rust-lld cannot read and every
# lua_* symbol comes back undefined at link time.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b16b52d60ae6dcca35721cdc21eadf535b68d84b705e2cf286901d5d0deb2fb3')

prepare() {
  cd "$pkgname-$pkgver"
  # Vendor dependencies up front so build() runs without network,
  # as makepkg expects.
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --profile dist
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  # The tarball has no .git, so cargo-husky would find the AUR clone's and fail.
  export CARGO_HUSKY_DONT_INSTALL_HOOKS=1
  # The IPC round-trip test spawns the built binary; no network.
  cargo test --frozen --profile dist
}

package() {
  cd "$pkgname-$pkgver"
  # install-system stages bin/ + share/ttymap/ under $pkgdir; it
  # never touches the live filesystem and never needs root. Its
  # cargo build is a cache hit on build()'s output (same
  # CARGO_TARGET_DIR), so nothing is fetched or recompiled here.
  make install-system DESTDIR="$pkgdir" PREFIX=/usr PROFILE=dist

  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 ttymap-app/assets/fonts/OFL.txt "$pkgdir/usr/share/licenses/$pkgname/OFL-JetBrainsMono.txt"
  install -Dm644 ttymap-engine/data/bridges-LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/ODbL-bridges.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
