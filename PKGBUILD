# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=pickr
pkgver=0.1.0
pkgrel=1
pkgdesc='Fast color picker for Hyprland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/pickr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
makedepends=('cargo')
# freezr has the code shared with shutr. Cargo expects it next to pickr.
_freezrver=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "freezr-$_freezrver.tar.gz::${url%/*}/freezr/archive/v$_freezrver.tar.gz")
sha256sums=('d07d812af1bbd35135d298088608d1b2fb51c7a626df57cab5d6fdbaf0780e03'
            '80f8fe976509a31e53421c4c26e9b8d28d9e0901ee1941f03007c57c32c82ac1')

prepare() {
  cd pickr
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd pickr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd pickr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd pickr
  install -Dm755 target/release/pickr "$pkgdir/usr/bin/pickr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
