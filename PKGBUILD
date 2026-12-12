# Maintainer: Kriblin
pkgname=wfinfo-ng
pkgver=0.4.0
pkgrel=1
pkgdesc="Linux-compatible Warframe relic reward value overlay (WFinfo port)"
arch=('x86_64')
url="https://gitlab.com/kriblin-tools/wfinfo-ng"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'leptonica' 'libcrypto-awslc' 'libx11' 'libxcb' 'libxkbcommon'
         'libxtst' 'mesa' 'tesseract' 'tesseract-data-eng' 'wayland')
makedepends=('cargo' 'clang' 'cmake' 'pkgconf')
optdepends=('xdg-desktop-portal: screen capture on Wayland'
            'pipewire: screen capture on Wayland')
conflicts=('wfinfo-ng-bin')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('34159cc6d8d081b3cebd841f02104df1067c8f3b2e35580b62925deba25e1d36')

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
    --bin wfinfo
}

package() {
  cd "$(_srcdir)"
  install -Dm755 target/release/wfinfo "$pkgdir/usr/bin/wfinfo"
  install -Dm644 packaging/wfinfo-ng.desktop "$pkgdir/usr/share/applications/wfinfo-ng.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
