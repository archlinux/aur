# Maintainer: gimgiwer <gimgiwer@gmail.com>

pkgname=wayfix-bin
pkgver=3.0.0
pkgrel=1
pkgdesc="Fix text typed in the wrong keyboard layout on Wayland with a single hotkey"
arch=('x86_64' 'aarch64')
url="https://github.com/gimgiwer/wayfix"
license=('GPL-3.0-or-later')
optdepends=(
  'libnotify: desktop error notifications'
  'wl-clipboard: clipboard fallback and one-shot paste'
  'wtype: keyboard fallback and one-shot paste'
  'systemd: user service and Plasma layout queries via busctl'
  'glib2: read GNOME input sources with gsettings'
)
provides=("wayfix=$pkgver" "layout-switcher=$pkgver")
conflicts=('wayfix' 'wayfix-git' 'layout-switcher' 'layout-switcher-git')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/wayfix-v$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/wayfix-v$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('48645b4c3ef069d3235a0ff847148efa85e269da8bcc4fd4f816cf3989d15cbe')
sha256sums_aarch64=('ad36e419acce0cdb2f29e9a837b00e0dccd96e0fac1dc14b5cd03d5f2208a07c')
install=wayfix.install

package() {
  install -Dm755 wayfix "$pkgdir/usr/bin/wayfix"
  ln -s wayfix "$pkgdir/usr/bin/layout-switcher"
  install -Dm644 wayfix.service "$pkgdir/usr/lib/systemd/user/wayfix.service"
  sed -i 's|^ExecStart=%h/.local/bin/|ExecStart=/usr/bin/|' "$pkgdir/usr/lib/systemd/user/wayfix.service"
  ln -s wayfix.service "$pkgdir/usr/lib/systemd/user/layout-switcher.service"
  install -Dm644 README.md "$pkgdir/usr/share/doc/wayfix/README.md"
  if [[ -f README-ru.md ]]; then
    install -Dm644 README-ru.md "$pkgdir/usr/share/doc/wayfix/README-ru.md"
  fi
  install -Dm644 layouts/*.toml -t "$pkgdir/usr/share/doc/wayfix/layouts"
  install -Dm644 LICENSE *.COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}
