# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=pickr
pkgver=0.2.0
pkgrel=1
pkgdesc='Fast color picker for Hyprland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/pickr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
makedepends=('cargo')
# freezr has the code shared with shutr, and confr the code for the config files.
# Cargo expects both next to pickr.
_freezrver=0.2.0
_confrver=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "freezr-$_freezrver.tar.gz::${url%/*}/freezr/archive/v$_freezrver.tar.gz"
        "confr-$_confrver.tar.gz::${url%/*}/confr/archive/v$_confrver.tar.gz")
sha256sums=('ac3615daced9173ce6f36725c5f2e036513007a8135c4a3e2587310f019e6b13'
            'a40dd2f2b99e2920bcbea8481621556e320feacd8a904b98a310720389e7fb79'
            '44c9aa5c1803fc9658b4e289839532a93507bffbccab87c1401ceb6c212c147d')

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
