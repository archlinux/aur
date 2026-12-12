# Maintainer: Your Name <your.email@example.com>

pkgname=aoc-tui-bin
_pkgname=aoc-tui
pkgver=0.7.0
pkgrel=1
pkgdesc="A terminal UI for Advent of Code (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/craftty-org/aoc-tui"
license=('GPL-3.0-or-later')
depends=('gcc-libs')
provides=("$_pkgname")
conflicts=("$_pkgname")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.xz::https://github.com/craftty-org/aoc-tui/releases/download/v$pkgver/aoc-tui-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.xz::https://github.com/craftty-org/aoc-tui/releases/download/v$pkgver/aoc-tui-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('eb20fca1ce8b103a83450c3259cee5d0fa73f82ad92dbb1632a94b15eed1baa5')
sha256sums_aarch64=('997ff7d110119fa3f6b9a202c355c3e95969e4e4a7cb090fd127e3cf00464df8')

package() {
  local _dir
  if [[ "$CARCH" == "x86_64" ]]; then
    _dir="aoc-tui-x86_64-unknown-linux-gnu"
  else
    _dir="aoc-tui-aarch64-unknown-linux-gnu"
  fi

  install -Dm755 "$_dir/aoc-tui" "$pkgdir/usr/bin/aoc-tui"
  install -Dm644 "$_dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$_dir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$_dir/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
