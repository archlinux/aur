# Maintainer: abderahim
pkgname=squeezer
pkgver=0.1.0
pkgrel=1
pkgdesc='Local desktop app to convert video, audio, images and PDFs, and compress images and PDFs'
arch=('x86_64')
url='https://github.com/rootedsage-sh/squeezer'
license=('MIT' 'OFL-1.1')
depends=('webkit2gtk-4.1' 'gtk3' 'hicolor-icon-theme')
makedepends=('cargo' 'nasm')
checkdepends=('ffmpeg')
optdepends=('ffmpeg: convert audio and video files')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'squeezer.desktop')
sha256sums=('aa4eab704fcc1552879308390eeaccc4c0dac7dc9f233879c8a9d458fbda0bab'
            '1d66b041a7730ee566a844b6a0e49db8b193af5ca01b5c2f1b31c666f0ce9d78')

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
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release -p squeezer-engine
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/squeezer" "$pkgdir/usr/bin/squeezer"
  install -Dm644 "src-tauri/icons/icon.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/squeezer.svg"
  install -Dm644 "$srcdir/squeezer.desktop" "$pkgdir/usr/share/applications/squeezer.desktop"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "ui/fonts/LICENSE-bricolage-grotesque.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-bricolage-grotesque.txt"
  install -Dm644 "ui/fonts/LICENSE-instrument-sans.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-instrument-sans.txt"
}
