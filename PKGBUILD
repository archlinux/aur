# Maintainer: Parvez Ali <https://github.com/hereparvezali>
pkgname=ppd-rs
pkgver=0.1.1
pkgrel=2
pkgdesc="Ultra-low-RAM standalone Rust replacement for tuned-ppd and power-profiles-daemon"
arch=('x86_64' 'aarch64')
url="https://github.com/hereparvezali/ppd-rs"
license=('MIT')
depends=('dbus' 'gcc-libs')
makedepends=('cargo')
optdepends=(
  'polkit: non-root D-Bus profile switching authorization'
  'upower: real-time AC/battery D-Bus signal updates'
)
provides=('power-profiles-daemon')
conflicts=('power-profiles-daemon' 'tuned-ppd' 'tlp-pd')
backup=('etc/ppd-rs.conf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1caa741dfba0041c9e7ee6d9f817cf19e454f4b1cf8ad70297ee808b8b258744')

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
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  ln -s ppd-rs "$pkgdir/usr/bin/powerprofilesctl"
}
