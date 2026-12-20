pkgname=daleph-launcher
pkgver=0.0.4
pkgrel=1
pkgdesc="Daleph themed Wayland application launcher with calculator, clipboard history, web search, and wallpaper picker"
arch=('x86_64')
url="https://github.com/dalmatheo/daleph"
license=('MIT')
groups=('daleph')
depends=('gcc-libs' 'glibc' 'wayland' 'libxkbcommon' 'fontconfig')
makedepends=('cargo' 'clang' 'lld')
optdepends=(
  'cliphist: built-in clipboard history extension'
  'wl-clipboard: copying calculator and clipboard entries'
  'xdg-utils: opening web search URLs'
  'awww: wallpaper picker and per-monitor randomizer'
)
options=('!debug' '!lto')
source=("daleph-$pkgver.tar.gz::https://github.com/dalmatheo/daleph/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('01bdfe6d2f6b57e133bfc24103ceab6918da1e426fcb295bf9102df5767ae17f')

prepare() {
  cd "$srcdir/daleph-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/daleph-$pkgver"
  unset RUSTFLAGS
  cargo build --release --frozen -p daleph-launcher
}

package() {
  cd "$srcdir/daleph-$pkgver"
  install -Dm755 "target/release/daleph-launcher" "$pkgdir/usr/bin/daleph-launcher"
  install -Dm644 "config/launcher.jsonc" "$pkgdir/usr/share/doc/daleph-launcher/examples/launcher.jsonc"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
