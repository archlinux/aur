# Maintainer: Parvez Ali <https://github.com/hereparvezali>
pkgname=ppd-rs
pkgver=0.1.2
pkgrel=1
pkgdesc="Ultra-low-RAM standalone Rust replacement for tuned-ppd and power-profiles-daemon"
arch=('x86_64' 'aarch64')
url="https://github.com/hereparvezali/ppd-rs"
license=('MIT')
depends=('dbus' 'glibc' 'libgcc')
makedepends=('cargo')
optdepends=(
  'polkit: non-root D-Bus profile switching authorization'
  'upower: real-time AC/battery D-Bus signal updates'
)
provides=('power-profiles-daemon')
conflicts=('power-profiles-daemon' 'tuned-ppd' 'tlp-pd')
backup=('etc/ppd-rs.conf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a2bbbf1ede957746604cadda99861b704133b0b33d1e61362a4b9a0ff9f8c634')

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
