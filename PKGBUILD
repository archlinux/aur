pkgname=pock
pkgver=0.3.0
pkgrel=1
pkgdesc="Fast translator popup for X11 desktops like dwm, with a command line and a local history"
arch=('x86_64')
url="https://pock.saeed.cool"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon-x11')
options=('!debug' '!lto')
makedepends=('cargo')
optdepends=('tesseract: read text on screen'
            'tesseract-data-eng: read english text on screen'
            'tesseract-data-ara: read arabic text on screen'
            'espeak-ng: offline pronunciation')
source=("$pkgname-$pkgver.tar.gz::https://github.com/saeeedhany/pock/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('215db28d12556bc9dcc16684a8b26d67f0bd3a1cd70bf525d6bd637fb82c474d')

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

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/pock "$pkgdir/usr/bin/pock"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
