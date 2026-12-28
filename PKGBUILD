# Maintainer: Aaron Roque Fonseca <https://github.com/aaronroquefonseca>
# AUR package `linux-trackpad-driver-app-git` (Trackpad Studio, VCS snapshot of main).
#
# Published as PKGBUILD in its own AUR repo, like PKGBUILD-git, which explains
# pkgver. Each release raises the version below here too.

pkgname=linux-trackpad-driver-app-git
pkgver=0.1.10.r0
pkgrel=1
pkgdesc="Trackpad Studio, an optional settings app for linux-trackpad-driver — git snapshot"
arch=('x86_64' 'aarch64')
url="https://github.com/aaronroquefonseca/linux-trackpad-driver"
license=('MIT' 'Apache-2.0')
# Only the -git driver: the app on main may need something no release has yet.
depends=('cairo' 'gcc-libs' 'glib2' 'glibc' 'graphene' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'linux-trackpad-driver-git>=0.1.7' 'pango')
makedepends=('cargo' 'git')
provides=("linux-trackpad-driver-app=$pkgver")
conflicts=('linux-trackpad-driver-app')
source=("${pkgname}::git+https://github.com/aaronroquefonseca/linux-trackpad-driver.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$pkgname/app"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
  cd "$pkgname/app"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname/app"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname"
  app/install.sh "$pkgdir"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
