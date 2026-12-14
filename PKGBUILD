# Maintainer: gimgiwer <gimgiwer@gmail.com>

pkgname=layout-switcher
pkgver=2.0.0
pkgrel=1
pkgdesc="Renamed to wayfix. Fix keyboard layout mistakes on Wayland"
arch=('x86_64' 'aarch64')
url="https://github.com/gimgiwer/wayfix"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libxkbcommon' 'xkeyboard-config')
makedepends=('cargo' 'libx11')
optdepends=(
  'wl-clipboard: clipboard fallback and one-shot paste'
  'wtype: keyboard fallback and one-shot paste'
  'procps-ng: send hotkey signals with pkill'
  'systemd: user service and Plasma layout queries via busctl'
  'glib2: read GNOME input sources with gsettings'
)
conflicts=('layout-switcher-git')
source=("wayfix-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d36851d4eeebc482f92994f3b0fee603c5ba7b4ed63b94285050de6ae4aab0a9')
install=layout-switcher.install

prepare() {
  cd "wayfix-$pkgver" || return 1
  export CARGO_HOME="$srcdir/cargo"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "wayfix-$pkgver" || return 1
  export CARGO_HOME="$srcdir/cargo"
  local -x RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  cargo build --frozen --release --target-dir target
}

check() {
  cd "wayfix-$pkgver" || return 1
  export CARGO_HOME="$srcdir/cargo"
  cargo test --frozen --target-dir target
}

package() {
  cd "wayfix-$pkgver" || return 1
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$pkgname.service" "$pkgdir/usr/lib/systemd/user/$pkgname.service"
  sed -i 's|^ExecStart=%h/.local/bin/|ExecStart=/usr/bin/|' "$pkgdir/usr/lib/systemd/user/$pkgname.service"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 layouts/*.toml -t "$pkgdir/usr/share/doc/$pkgname/layouts"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
