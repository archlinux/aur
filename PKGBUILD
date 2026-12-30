# Maintainer: Yusuf Aktepe <yusuf at yusufaktepe dot com>

pkgname=saklasak
pkgver=0.8.1
pkgrel=1
pkgdesc='Clipboard history manager for X11 and Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/yusufaktepe/saklasak'
license=('MIT')
depends=('libgcc' 'glibc' 'sqlite')
makedepends=('cargo')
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
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('947426324f7b752c59141ac2a0cce57243857ccf40153fc674cc633fc6e1ff6d')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_PROFILE_RELEASE_STRIP=false
  cargo build --frozen --release --no-default-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/saklasak -t "$pkgdir/usr/bin/"
  install -Dm755 contrib/fzf-saklasak contrib/rofi-saklasak -t "$pkgdir/usr/bin/"
  sed -e '/^#/d' -e 's|^ExecStart=.*|ExecStart=/usr/bin/saklasak daemon|' contrib/saklasak.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/saklasak.service"
  install -Dm644 completions/_saklasak -t "$pkgdir/usr/share/zsh/site-functions/"
  install -Dm644 completions/saklasak.fish -t "$pkgdir/usr/share/fish/vendor_completions.d/"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
