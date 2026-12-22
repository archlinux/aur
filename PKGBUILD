pkgname=daleph-bar
pkgver=0.0.5
pkgrel=1
pkgdesc="Daleph Wayland/Hyprland status bar, Control Center, and native notification daemon"
arch=('x86_64')
url="https://github.com/dalmatheo/daleph"
license=('MIT')
groups=('daleph')
depends=('gcc-libs' 'glibc' 'wayland' 'libxkbcommon' 'fontconfig')
makedepends=('cargo' 'clang' 'lld')
optdepends=(
  'networkmanager: Wi-Fi controls in Control Center'
  'bluez: Bluetooth controls in Control Center'
  'wireplumber: PipeWire audio mixer and device switching'
  'curl: remote notification GIF/image previews'
  'ffmpeg: animated GIF and WebP notification previews'
)
options=('!debug' '!lto')
source=("daleph-$pkgver.tar.gz::https://github.com/dalmatheo/daleph/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('766e4dbe7a99313553d797196ca540fe9c71f5952105ed100a4b585633659bc1')

prepare() {
  cd "$srcdir/daleph-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/daleph-$pkgver"
  unset RUSTFLAGS
  cargo build --release --frozen -p daleph-bar
}

package() {
  cd "$srcdir/daleph-$pkgver"
  install -Dm755 "target/release/daleph-bar" "$pkgdir/usr/bin/daleph-bar"
  install -Dm644 "config/bar.jsonc" "$pkgdir/usr/share/doc/daleph-bar/examples/bar.jsonc"
  install -Dm644 "config/theme.json" "$pkgdir/usr/share/doc/daleph-bar/examples/theme.json"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
