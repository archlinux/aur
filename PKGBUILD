# Maintainer: Yusuf Aktepe <yusuf at yusufaktepe dot com>

_pkgname=saklasak
pkgname=${_pkgname}-bin
pkgver=0.8.0
pkgrel=1
pkgdesc='Clipboard history manager for X11 and Wayland (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/yusufaktepe/saklasak'
license=('MIT')
optdepends=(
  'fzf: fzf-saklasak menu'
  'rofi: rofi-saklasak menu'
  'qrencode: QR codes in the menus'
  'chafa: images in fzf-saklasak in sixel terminals'
  'xdotool: paste from rofi-saklasak on X11'
  'wtype: paste from rofi-saklasak on Wayland'
  'ydotool: paste from rofi-saklasak on KDE Wayland'
  'xclip: show the primary selection in rofi-saklasak on X11'
  'wl-clipboard: show the primary selection in rofi-saklasak on Wayland'
  'xdg-utils: open images and QR codes from the menus'
  'xdg-terminal-exec: open the editor from rofi-saklasak without $TERMINAL'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('26d227dc2a8e4691f78a5cdffb7b6a9e947faedd0b677cbc2d39ede38927db92')
sha256sums_aarch64=('7229e118ec6581f4796d759c2f89a9bbbc7547adebdcdd80b2cf9a008c2d53cf')

package() {
  cd "$_pkgname-$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 saklasak -t "$pkgdir/usr/bin/"
  install -Dm755 contrib/fzf-saklasak contrib/rofi-saklasak -t "$pkgdir/usr/bin/"
  sed -e '/^#/d' -e 's|^ExecStart=.*|ExecStart=/usr/bin/saklasak daemon|' contrib/saklasak.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/saklasak.service"
  install -Dm644 completions/_saklasak -t "$pkgdir/usr/share/zsh/site-functions/"
  install -Dm644 completions/saklasak.fish -t "$pkgdir/usr/share/fish/vendor_completions.d/"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
