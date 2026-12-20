pkgname=daleph-greeter
pkgver=0.0.4
pkgrel=1
pkgdesc="Daleph themed Wayland greeter for greetd with keyboard layout and background controls"
arch=('x86_64')
url="https://github.com/dalmatheo/daleph"
license=('MIT')
groups=('daleph')
depends=('gcc-libs' 'glibc' 'wayland' 'libxkbcommon' 'fontconfig')
makedepends=('cargo' 'clang' 'lld')
optdepends=(
  'greetd: login daemon managing Wayland greeter and user sessions'
  'hyprland: Wayland compositor running the greeter screen'
  'ffmpeg: WebP background image decoding'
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
  cargo build --release --frozen -p daleph-greeter
}

package() {
  cd "$srcdir/daleph-$pkgver"
  install -Dm755 "target/release/daleph-greeter" "$pkgdir/usr/bin/daleph-greeter"
  install -Dm644 "config/greeter.jsonc" "$pkgdir/usr/share/doc/daleph-greeter/examples/greeter.jsonc"
  install -Dm644 "config/greetd/config.toml" "$pkgdir/usr/share/doc/daleph-greeter/examples/greetd-config.toml"
  install -Dm644 "config/greetd/hyprland-greeter.lua" "$pkgdir/usr/share/doc/daleph-greeter/examples/hyprland-greeter.lua"
  install -Dm644 "config/greetd/hyprland-greeter.conf" "$pkgdir/usr/share/doc/daleph-greeter/examples/hyprland-greeter.conf"
  install -Dm755 "config/greetd/daleph-greeter-setup.sh" "$pkgdir/usr/share/doc/daleph-greeter/daleph-greeter-setup.sh"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
