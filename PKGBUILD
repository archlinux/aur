# Maintainer: gimgiwer <gimgiwer@gmail.com>

pkgname=wayfix
pkgver=3.0.0
pkgrel=1
pkgdesc="Fix text typed in the wrong keyboard layout on Wayland with a single hotkey"
arch=('x86_64' 'aarch64')
url="https://github.com/gimgiwer/wayfix"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libxkbcommon' 'xkeyboard-config')
makedepends=('cargo' 'libx11')
optdepends=(
  'libnotify: desktop error notifications'
  'wl-clipboard: clipboard fallback and one-shot paste'
  'wtype: keyboard fallback and one-shot paste'
  'systemd: user service and Plasma layout queries via busctl'
  'glib2: read GNOME input sources with gsettings'
)
provides=("layout-switcher=$pkgver")
conflicts=('layout-switcher' 'layout-switcher-git' 'wayfix-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('06dba756f85356dda2779058e79b8db42619ea06bf26d9854a28dce481d60f42')
install=wayfix.install

prepare() {
  cd "$pkgname-$pkgver" || return 1
  export CARGO_HOME="$srcdir/cargo"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver" || return 1
  export CARGO_HOME="$srcdir/cargo"
  local -x RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  cargo build --frozen --release --target-dir target
}

check() {
  cd "$pkgname-$pkgver" || return 1
  export CARGO_HOME="$srcdir/cargo"
  cargo test --frozen --target-dir target
}

package() {
  cd "$pkgname-$pkgver" || return 1
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  ln -s wayfix "$pkgdir/usr/bin/layout-switcher"
  install -Dm644 "$pkgname.service" "$pkgdir/usr/lib/systemd/user/$pkgname.service"
  sed -i 's|^ExecStart=%h/.local/bin/|ExecStart=/usr/bin/|' "$pkgdir/usr/lib/systemd/user/$pkgname.service"
  ln -s wayfix.service "$pkgdir/usr/lib/systemd/user/layout-switcher.service"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  if [[ -f README-ru.md ]]; then
    install -Dm644 README-ru.md "$pkgdir/usr/share/doc/$pkgname/README-ru.md"
  fi
  install -Dm644 layouts/*.toml -t "$pkgdir/usr/share/doc/$pkgname/layouts"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
