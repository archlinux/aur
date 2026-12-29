# Maintainer: Kriblin
pkgname=wfinfo-rs
pkgver=0.8.0
pkgrel=1
pkgdesc="Linux-compatible Warframe relic reward value overlay (WFinfo port)"
arch=('x86_64')
url="https://gitlab.com/kriblin-tools/wfinfo-rs"
license=('GPL-3.0-only' 'OFL-1.1')
depends=('glibc' 'leptonica' 'libcrypto-awslc' 'libgcc' 'libpipewire' 'libstdc++' 'libx11'
         'libxcb' 'libxkbcommon' 'mesa' 'tesseract' 'tesseract-data-eng' 'wayland')
makedepends=('cargo' 'clang' 'cmake' 'pkgconf')
optdepends=('xdg-desktop-portal: screen capture on Wayland'
            'pipewire: screen capture on Wayland')
conflicts=('wfinfo-rs-bin')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('6d2adc08d59b4de671c5af01e11b1f233ff10e94bfcdfca18d354c1fef3f9ff7')

_srcdir() { echo "$srcdir/$pkgname-v$pkgver"; }

prepare() {
  cd "$(_srcdir)"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$(_srcdir)"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --no-default-features --features system-tesseract \
    --bin wfinfo-rs
}

package() {
  cd "$(_srcdir)"
  install -Dm755 target/release/wfinfo-rs "$pkgdir/usr/bin/wfinfo-rs"
  install -Dm644 packaging/wfinfo-rs.desktop "$pkgdir/usr/share/applications/wfinfo-rs.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/fonts" assets/fonts/*.txt
}
