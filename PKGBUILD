# Maintainer: Alexandre Bury <alexandre.bury@gmail.com>

pkgbase=laser-view
pkgname=(laser-view laser-view-thumbnailer)
pkgver=0.8.1
pkgrel=1
pkgdesc="Previews of laser cutting SVGs: a 3D view of the cut parts with their engraves and scores"
arch=('x86_64' 'aarch64')
url="https://github.com/gyscos/laser-view"
license=('MIT')
makedepends=('cargo')
source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('71fc5f485e4e9774cade82d34e08dd55498cd9be6e4045a1faf81f0fc570b7af')

prepare() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package_laser-view() {
  depends=('gcc-libs' 'glibc')

  cd "$pkgbase-$pkgver"
  install -Dm755 target/release/laser-view "$pkgdir/usr/bin/laser-view"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 data/config.toml "$pkgdir/usr/share/doc/$pkgname/config.toml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_laser-view-thumbnailer() {
  pkgdesc="Thumbnails of laser cutting SVGs (*.laser.svg) for file managers, drawn by laser-view"
  arch=('any')
  depends=("laser-view=$pkgver" 'shared-mime-info')

  cd "$pkgbase-$pkgver"
  install -Dm644 data/laser-svg.xml "$pkgdir/usr/share/mime/packages/laser-svg.xml"
  install -Dm644 data/laser-view.thumbnailer "$pkgdir/usr/share/thumbnailers/laser-view.thumbnailer"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
