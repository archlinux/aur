# Maintainer: Riley Thompson
# Written by upgr's release workflow (.forgejo/scripts/aur.py) for each release.

pkgname="upgr"
pkgver="0.2.2"
pkgrel="1"
pkgdesc="One frontend for every package manager: upgrade, search, install and remove from a CLI or a GUI"
arch=("x86_64" "aarch64")
url="https://git.dhopcs.org/riley/upgr"
license=("MIT OR Apache-2.0")
depends=(
  "gcc-libs"
  "glibc"
  "libglvnd"
  "libx11"
  "libxcursor"
  "libxi"
  "libxkbcommon"
  "libxkbcommon-x11"
  "libxrandr"
  "wayland"
)
makedepends=("cargo")
optdepends=(
  "paru: AUR packages"
  "yay: AUR packages, when paru isn't installed"
  "xdg-desktop-portal: choosing a directory in the app"
)
source=("upgr-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=("81b5f0e0c9fa32a8671e7b435b8c1692ed10b8431e53d88a884588c070aced3d")

prepare() {
  cd upgr
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd upgr
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd upgr
  install -Dm755 target/release/upgr "$pkgdir/usr/bin/upgr"
  install -Dm644 assets/upgr.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname/"
  target/release/upgr completions bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/upgr"
  target/release/upgr completions zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_upgr"
  target/release/upgr completions fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/upgr.fish"
}
