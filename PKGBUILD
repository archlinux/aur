# Maintainer: Kriblin
pkgname=wfinfo-rs
pkgver=0.5.0
pkgrel=1
pkgdesc="Linux-compatible Warframe relic reward value overlay (WFinfo port)"
arch=('x86_64')
url="https://gitlab.com/kriblin-tools/wfinfo-rs"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'leptonica' 'libcrypto-awslc' 'libx11' 'libxcb' 'libxkbcommon'
         'libxtst' 'mesa' 'tesseract' 'tesseract-data-eng' 'wayland')
makedepends=('cargo' 'clang' 'cmake' 'pkgconf')
optdepends=('xdg-desktop-portal: screen capture on Wayland'
            'pipewire: screen capture on Wayland')
conflicts=('wfinfo-rs-bin')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('bcc430b8a8e4ee012effa24825de153cd1457b9480552f65e4d2d76f7ed1dc64')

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
}
