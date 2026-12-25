# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=shutr
pkgver=1.0.1
pkgrel=1
pkgdesc='Fast screenshot tool for Hyprland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/shutr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
makedepends=('cargo')
# freezr has the code shared with pickr. Cargo expects it next to shutr.
_freezrver=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "freezr-$_freezrver.tar.gz::${url%/*}/freezr/archive/v$_freezrver.tar.gz")
sha256sums=('f1302add1c91b521bea6e61fac6001699be8e65b4a7fdb46a8a9350c25b666e4'
            '80f8fe976509a31e53421c4c26e9b8d28d9e0901ee1941f03007c57c32c82ac1')

prepare() {
  cd shutr
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd shutr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd shutr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd shutr
  install -Dm755 target/release/shutr "$pkgdir/usr/bin/shutr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
