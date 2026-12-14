# Maintainer: MuhammadAshouri <MuhammadAshouri@protonmail.com>
pkgname=gologah
pkgver=1.2.1
pkgrel=1
pkgdesc="Desktop app for finding system bottlenecks and checking game requirements"
arch=('x86_64')
url="https://github.com/Rayiumir/gologah"
license=('GPL-3.0-only')
depends=(
  'fontconfig'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
makedepends=('cargo' 'git' 'pkgconf')
optdepends=('xdg-desktop-portal: file chooser integration on desktop environments that use portals')
options=('!lto')
source=("$pkgname::git+https://github.com/Rayiumir/gologah.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
  cd "$srcdir/$pkgname"
  export CARGO_HOME="$srcdir/cargo-home"
  local rust_target
  rust_target="$(rustc -vV | sed -n 's/^host: //p')"
  cargo fetch --locked --target "$rust_target"
}

build() {
  cd "$srcdir/$pkgname"
  export CARGO_HOME="$srcdir/cargo-home"
  cargo build --frozen --release --bin gologah
}

check() {
  cd "$srcdir/$pkgname"
  export CARGO_HOME="$srcdir/cargo-home"
  cargo test --frozen
}

package() {
  cd "$srcdir/$pkgname"

  install -Dm755 target/release/gologah "$pkgdir/usr/bin/gologah"
  install -Dm644 debian/gologah.desktop \
    "$pkgdir/usr/share/applications/gologah.desktop"
  install -Dm644 logo/logo.png "$pkgdir/usr/share/pixmaps/gologah.png"
  install -Dm644 LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
