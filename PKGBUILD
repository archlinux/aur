# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=shutr
pkgver=1.1.0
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
_confrver=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "freezr-$_freezrver.tar.gz::${url%/*}/freezr/archive/v$_freezrver.tar.gz"
        "confr-$_confrver.tar.gz::${url%/*}/confr/archive/v$_confrver.tar.gz")
sha256sums=('705bcfc32ad66caca3fff6667c760f10ec2456b3cef84f0cd1684e9bdc362b59'
            'a40dd2f2b99e2920bcbea8481621556e320feacd8a904b98a310720389e7fb79'
            '44c9aa5c1803fc9658b4e289839532a93507bffbccab87c1401ceb6c212c147d')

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
