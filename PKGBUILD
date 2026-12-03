# Maintainer: TheWeirdDev  <alireza6677 at gmail dot com>
pkgname=nautilus-flash
pkgver=0.1.1
pkgrel=1
pkgdesc='Windows-style copy progress dialog and faster copy engine for Nautilus'
arch=(x86_64 aarch64)
url='https://github.com/TheWeirdDev/nautilus-flash'
license=(GPL-3.0-or-later)
depends=(
  dbus
  gcc-libs
  glib2
  glibc
  gtk4
  libadwaita
  nautilus
  python-gobject
  python-nautilus
)
makedepends=(cargo)
options=(!debug)
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('d4d449569c1bbd27f8dcdcb0643bcfdf33817f22225e45433a0388175727ed3b')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release -p flash-ui -p flash-cli
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release --workspace
}

package() {
  cd "$pkgname-$pkgver"
  packaging/stage.sh --destdir "$pkgdir" --prefix /usr --build-dir target/release
}
