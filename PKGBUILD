# Maintainer: Kriblin
pkgname=wfinfo-ng
pkgver=0.3.0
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
sha256sums=('972703b2b5d5565c49b09fd9a04993a535f9480993f803f68af0743ebe1c5fc0')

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
    --bin wfinfo --bin wfinfo-settings --bin wfinfo-relics --bin wfinfo-ability-timer
}

package() {
  cd "$(_srcdir)"
  local bin
  for bin in wfinfo wfinfo-settings wfinfo-relics wfinfo-ability-timer; do
    install -Dm755 "target/release/$bin" "$pkgdir/usr/bin/$bin"
  done
  install -Dm644 packaging/wfinfo-ng.desktop "$pkgdir/usr/share/applications/wfinfo-ng.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
