# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=shutr
pkgver=1.2.0
pkgrel=1
pkgdesc='Fast screenshot tool for Hyprland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/shutr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
makedepends=('cargo')
# freezr has the code shared with pickr, and confr the code for the config files.
# Cargo expects both next to shutr.
_freezrver=0.2.0
_confrver=0.2.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "freezr-$_freezrver.tar.gz::${url%/*}/freezr/archive/v$_freezrver.tar.gz"
        "confr-$_confrver.tar.gz::${url%/*}/confr/archive/v$_confrver.tar.gz")
sha256sums=('0fc1dcda45f7495b8d5ddce1f8a1fa5562a45a7ec06338d7f1e0662d18c8ffb0'
            'a40dd2f2b99e2920bcbea8481621556e320feacd8a904b98a310720389e7fb79'
            '9063a4d020b9a69a0b60264034129c3002d453dd029cb733ee334966443113b6')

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
