# Maintainer: Dmitry <dimflix.official@gmail.com>
pkgname=purrbox
pkgver=0.1.0
pkgrel=1
pkgdesc="Lightweight on-device voice dictation built on tinyasr (Wayland/X11)"
arch=('x86_64' 'aarch64')
url="https://github.com/meowrch/purrbox"
license=('GPL-3.0-or-later')
depends=(
  'gtk3'
  'gtk-layer-shell'
  'pipewire-audio'
  'ffmpeg'
  'libnotify'
  'wl-clipboard'
)
optdepends=(
  'wtype: вставка текста и live typing на Wayland'
  'xdotool: вставка текста и live typing на X11 (bspwm)'
  'xclip: буфер обмена на X11'
  'hyprland: отправка Ctrl+V через hyprctl'
  'pawlette: цвета капсулы из темы рабочего стола'
)
makedepends=('rust' 'pkgconf' 'gcc')
options=('!debug')
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a2c71ab6ce0a81b412ee63d3f395ac5b9bfd362509253ff8830894c6605b01dd')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export CARGO_HOME="$srcdir/cargo-home"
  cargo build --release --frozen --locked
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 target/release/purrbox "$pkgdir/usr/bin/purrbox"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 contrib/pill-colors.conf.pawlette \
    "$pkgdir/usr/share/purrbox/pill-colors.conf.pawlette"
}
