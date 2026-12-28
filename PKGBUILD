# Maintainer: Aaron Roque Fonseca <https://github.com/aaronroquefonseca>
# TEMPLATE for AUR `linux-trackpad-driver-app` (Trackpad Studio, source build).
#
# DO NOT publish this file directly. render-aur.sh fills 0.1.10 and
# 79632335ce558689479587d851e3243cf7492720b92ea137cf17dd6f2f2363e5, from the same tag tarball as `linux-trackpad-driver`. See
# packaging/arch/README.md for the contract.

pkgname=linux-trackpad-driver-app
pkgver=0.1.10
pkgrel=1
pkgdesc="Trackpad Studio, an optional settings app for linux-trackpad-driver"
arch=('x86_64' 'aarch64')
url="https://github.com/aaronroquefonseca/linux-trackpad-driver"
license=('MIT' 'Apache-2.0')
depends=('cairo' 'gcc-libs' 'glib2' 'glibc' 'graphene' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'linux-trackpad-driver>=0.1.7' 'pango')
makedepends=('cargo')
source=("linux-trackpad-driver-$pkgver.tar.gz::https://github.com/aaronroquefonseca/linux-trackpad-driver/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('79632335ce558689479587d851e3243cf7492720b92ea137cf17dd6f2f2363e5')

prepare() {
  cd "linux-trackpad-driver-$pkgver/app"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
  cd "linux-trackpad-driver-$pkgver/app"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "linux-trackpad-driver-$pkgver/app"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "linux-trackpad-driver-$pkgver"
  app/install.sh "$pkgdir"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
