# Maintainer: mellen <mellen@heatsync.org>
#
# Deliberately does NOT declare provides=('heatsync') or conflicts=('heatsync').
# An unrelated MIT project of the same name ships `heatsync-bin` on the AUR and
# that package claims both. Ours installs /usr/bin/heatsync-tui, so the two can
# sit on the same machine without pacman having to pick one.

pkgname=heatsync-tui
pkgver=0.20.7
pkgrel=2
pkgdesc='heat-sorted live multichat in the terminal — twitch, kick + youtube (read-only), real emotes, vim keys'
arch=('x86_64' 'aarch64')
url='https://github.com/mellen9999/heatsync-tui'
license=('MIT')
# ring's C/asm objects break under makepkg's default LTO — undefined
# ring_core_* symbols at link. Standard fix for ring-dependent Rust crates.
options=('!lto')
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
optdepends=('noto-fonts-emoji: emoji pictures on the bare linux console')
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('f43b591d3a61ce342db98becf5d906ed98ea5ae2c783d54ebb86b3fdfa826317')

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
  # the program just built starts and says its version. the test suite is not run here: it runs on linux,
  # mac and windows on every change, and against this very tarball before a release (scripts/packaged-test.sh).
  # on a user's machine it failed for reasons that were the machine's: the terminal the build ran in
  # (0.20.7: the linux console, kitty, wezterm, iterm2), a busy disk, a slow board
  [ "$(target/release/$pkgname --version)" = "$pkgname $pkgver" ]
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
  # short alias — no pacman package claims /usr/bin/hs
  ln -s heatsync-tui "$pkgdir/usr/bin/hs"
  install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE THIRD-PARTY-NOTICES.txt
  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
}
