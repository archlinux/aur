# Maintainer: Max Roder <maxroder@mailbox.org>

pkgname=screepy
pkgver=0.1.18
pkgrel=2
pkgdesc="Screenshot, screen recording, OCR and QR tool for Hyprland, Sway and other layer-shell Wayland compositors"
arch=('x86_64' 'aarch64')
url="https://github.com/erencanucarr/screepy"
license=('MIT')
depends=(
  'libgcc'
  'glibc'
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'graphene'
  'gtk4'
  'gtk4-layer-shell'
  'libnotify'
  'libxkbcommon'
  'pango'
  'wayland'
  'xdg-utils'
)
makedepends=('cargo')
optdepends=(
  'grim: capture fallback for compositors without the screencopy protocols'
  'wl-clipboard: clipboard command-line tools'
  'tesseract: text recognition'
  'tesseract-data-eng: English text recognition model'
  'tesseract-data-tur: Turkish text recognition model'
  'zbar: QR code reading'
  'wf-recorder: video and GIF recording'
  'ffmpeg: GIF conversion'
  'wireplumber: desktop audio in recordings (wpctl)'
  'pipewire: desktop audio and microphone in recordings (pw-dump, pw-loopback)'
  'curl: download the PP-OCRv5 models (screepy models --install)'
  'xdg-desktop-portal-kde: screenshots on KDE Plasma'
)
options=('!lto')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e0df189ff44c78592f41bd3c6c7c2c4519d68596bc95ee0b954a0062dea17ea6')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
  rm -rf man completions
  target/release/screepy manpage man
  mkdir -p completions
  for shell in bash fish zsh; do
    target/release/screepy completions "$shell" > "completions/screepy.$shell"
  done
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/screepy "$pkgdir/usr/bin/screepy"
  install -Dm644 -t "$pkgdir/usr/share/man/man1" man/*.1
  install -Dm644 completions/screepy.bash "$pkgdir/usr/share/bash-completion/completions/screepy"
  install -Dm644 completions/screepy.fish "$pkgdir/usr/share/fish/vendor_completions.d/screepy.fish"
  install -Dm644 completions/screepy.zsh "$pkgdir/usr/share/zsh/site-functions/_screepy"
  install -Dm644 packaging/screepy.service "$pkgdir/usr/lib/systemd/user/screepy.service"
  install -Dm644 packaging/screepy.desktop "$pkgdir/usr/share/applications/screepy.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
