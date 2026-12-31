pkgname=ayn
pkgver=0.2.0
pkgrel=1
pkgdesc="Find any word on your X11 screen, in any program and even inside pictures"
arch=('x86_64')
url="https://github.com/saeeedhany/ayn"
license=('MIT' 'Apache-2.0')
depends=('fontconfig' 'glibc' 'libgcc' 'libgomp' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'tesseract' 'tesseract-data-eng')
makedepends=('cargo')
optdepends=('tesseract-data-ara: read arabic, other languages work the same way')
options=('!debug' '!lto')
_data=4.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "eng-fast-$_data.traineddata::https://github.com/tesseract-ocr/tessdata_fast/raw/$_data/eng.traineddata")
sha256sums=('46566436067d812cd0f81dcc8a9b5ed3ebb3134d562a4f837bb3c2d5b9c8bf76'
            '7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2')

prepare() {
  cd "ayn-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "ayn-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin ayn
}

check() {
  cd "ayn-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --lib
}

package() {
  install -Dm644 "eng-fast-$_data.traineddata" "$pkgdir/usr/share/ayn/tessdata/eng.traineddata"
  cd "ayn-$pkgver"
  install -Dm755 target/release/ayn "$pkgdir/usr/bin/ayn"
  install -Dm644 ayn.1 "$pkgdir/usr/share/man/man1/ayn.1"
  install -Dm644 config.example "$pkgdir/usr/share/ayn/config.example"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
