# Maintainer: worstmageplayer
pkgname=taskview
pkgver=0.1.3
pkgrel=1
pkgdesc="Linux desktop calendar built with Rust (egui/eframe) for dated, undated, and recurring tasks"
arch=('x86_64' 'aarch64')
url="https://github.com/worstmageplayer/taskview"
license=('GPL-3.0-only')
depends=('libxkbcommon' 'wayland' 'libx11' 'libxcb' 'libglvnd')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3be126a513ca497b4a1dbc19725068f285793eb43e4bb12bdb30527a3e08e4de')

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
  install -Dm755 "target/release/taskview" "$pkgdir/usr/bin/taskview"
  install -Dm644 "packaging/taskview.desktop" "$pkgdir/usr/share/applications/taskview.desktop"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
