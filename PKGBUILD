# Maintainer: Faris Aghna <frsaghna@gmail.com>
pkgname=zeiger-bin
pkgver=0.7.5_beta
pkgrel=1
pkgdesc='Phone as trackpad, keyboard and clipboard - one command, QR scan, no tray GUI (beta binary)'
arch=('x86_64')
url='https://github.com/frsaghna/zeiger'
license=('MIT')
options=(!debug !strip)
provides=('zeiger')
conflicts=('zeiger')
optdepends=(
  'wl-clipboard: clipboard support on Wayland'
  'xclip: clipboard support on X11'
)
source=(
  "zeiger-linux-x86_64-$pkgver::https://github.com/frsaghna/zeiger/releases/download/v0.7.5-beta/zeiger-linux-x86_64"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/frsaghna/zeiger/v0.7.5-beta/LICENSE"
)
sha256sums=('78ae2e35f7cbad4644c5c8222c9b322a0b3d174b3acccae552bb99538fc63bd4'
            '0c813d96598275718e584db45e901d7ecd36cca49079389aa8b6ded1d546e5da')

package() {
  install -Dm755 "$srcdir/zeiger-linux-x86_64-$pkgver" "$pkgdir/usr/bin/zeiger"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
