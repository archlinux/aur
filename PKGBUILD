# Maintainer: JC Olivares <juancri at gmail dot com>
pkgname=cubeta
pkgver=0.1.0
pkgrel=1
pkgdesc='Two-pane file browser for Amazon S3 and S3-compatible storage'
arch=('x86_64' 'aarch64')
url='https://github.com/juancri/cubeta'
license=('GPL-3.0-or-later')
depends=('gtk4' 'libadwaita' 'glib2' 'pango' 'graphene' 'gcc-libs' 'glibc')
makedepends=('cargo' 'cmake' 'clang')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e39463a6a0daef53e67760603c55af9ca785fbecb090d9c3165816e6a08f6bbd')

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
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/cubeta -t "$pkgdir/usr/bin"
  install -Dm644 data/io.github.juancri.Cubeta.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 data/io.github.juancri.Cubeta.metainfo.xml -t "$pkgdir/usr/share/metainfo"
  for size in 16 32 48 64 128 256 512; do
    install -Dm644 "data/icons/hicolor/${size}x${size}/apps/io.github.juancri.Cubeta.png" \
      -t "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
  done
}
