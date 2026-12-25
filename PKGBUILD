# Maintainer: Parvez Ali <https://github.com/hereparvezali>
pkgname=ppd-rs
pkgver=0.1.0
pkgrel=1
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
sha256sums=('22e3c44d1019e7bf8a3f5c1644918cc4038241b6a2612df3c97aa4af089e25be')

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
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  ln -s ppd-rs "$pkgdir/usr/bin/powerprofilesctl"
}
