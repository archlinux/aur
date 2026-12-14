# Maintainer: gimgiwer <gimgiwer@gmail.com>

pkgname=wayfix-git
pkgver=2.5.0.r2.g56a25a7
pkgrel=1
pkgdesc="Fix text typed in the wrong keyboard layout on Wayland with a single hotkey"
arch=('x86_64' 'aarch64')
url="https://github.com/gimgiwer/wayfix"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libxkbcommon' 'xkeyboard-config')
makedepends=('git' 'cargo' 'libx11')
optdepends=(
  'libnotify: desktop error notifications'
  'wl-clipboard: clipboard fallback and one-shot paste'
  'wtype: keyboard fallback and one-shot paste'
  'systemd: user service and Plasma layout queries via busctl'
  'glib2: read GNOME input sources with gsettings'
)
provides=("wayfix=$pkgver" "layout-switcher=$pkgver")
conflicts=('layout-switcher' 'layout-switcher-git' 'wayfix' 'wayfix-bin')
source=("wayfix::git+$url.git#branch=master")
sha256sums=('SKIP')
install=wayfix.install

pkgver() {
  cd wayfix || return 1
  git describe --tags --long --match 'v[0-9]*' --abbrev=7 |
    sed 's/^v//;s/-/.r/;s/-/./'
}

prepare() {
  cd wayfix || return 1
  export CARGO_HOME="$srcdir/cargo"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd wayfix || return 1
  export CARGO_HOME="$srcdir/cargo"
  local -x RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  cargo build --frozen --release --target-dir target
}

check() {
  cd wayfix || return 1
  export CARGO_HOME="$srcdir/cargo"
  cargo test --frozen --target-dir target
}

package() {
  cd wayfix || return 1
  install -Dm755 "target/release/wayfix" "$pkgdir/usr/bin/wayfix"
  ln -s wayfix "$pkgdir/usr/bin/layout-switcher"
  install -Dm644 "wayfix.service" "$pkgdir/usr/lib/systemd/user/wayfix.service"
  sed -i 's|^ExecStart=%h/.local/bin/|ExecStart=/usr/bin/|' "$pkgdir/usr/lib/systemd/user/wayfix.service"
  ln -s wayfix.service "$pkgdir/usr/lib/systemd/user/layout-switcher.service"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 layouts/*.toml -t "$pkgdir/usr/share/doc/$pkgname/layouts"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
