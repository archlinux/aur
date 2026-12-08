# Maintainer: Riley Thompson
# Written by upgr's release workflow (.forgejo/scripts/aur.py) for each release.

pkgname="upgr-bin"
pkgver="0.2.1"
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
optdepends=(
  "paru: AUR packages"
  "yay: AUR packages, when paru isn't installed"
  "xdg-desktop-portal: choosing a directory in the app"
)
provides=("upgr")
conflicts=("upgr")
options=("!debug")
source_x86_64=(
  "upgr-$pkgver-x86_64.tar.xz::$url/releases/download/v$pkgver/upgr-x86_64-unknown-linux-gnu.tar.xz"
)
sha256sums_x86_64=(
  "aec16144ecec89af5dd6fe5634b79a54eda6f185a5a572390561363e6040dcda"
)
source_aarch64=(
  "upgr-$pkgver-aarch64.tar.xz::$url/releases/download/v$pkgver/upgr-aarch64-unknown-linux-gnu.tar.xz"
)
sha256sums_aarch64=(
  "1fafffe057e03ffed940113cdd72d302f1de2e5ad1d02f6d86acc1d55c1b8f91"
)

package() {
  cd "upgr-$CARCH-unknown-linux-gnu"
  install -Dm755 ./upgr "$pkgdir/usr/bin/upgr"
  install -Dm644 upgr.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname/"
  ./upgr completions bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/upgr"
  ./upgr completions zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_upgr"
  ./upgr completions fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/upgr.fish"
}
